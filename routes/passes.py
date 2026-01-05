from flask import Blueprint, request, jsonify, render_template, current_app
from flask_login import login_required, current_user
from models import db, Pass
from datetime import datetime, timedelta
from werkzeug.utils import secure_filename
import secrets
import os
import qrcode

passes_bp = Blueprint('passes', __name__)

PRICES = {
    'pune': {'daily': 100, 'monthly': 1000, 'yearly': 10000},
    'nagpur': {'daily': 80, 'monthly': 800, 'yearly': 8000},
    'mumbai': {'daily': 150, 'monthly': 1500, 'yearly': 15000}
}

def generate_qr(data):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    filename = f"qr_{data}.png"
    static_dir = os.path.join(current_app.root_path, 'static', 'qr_codes')
    os.makedirs(static_dir, exist_ok=True)
    filepath = os.path.join(static_dir, filename)
    img.save(filepath)
    return f"static/qr_codes/{filename}"

@passes_bp.route('/buy', methods=['GET', 'POST'])
@login_required
def buy_pass():
    if request.method == 'GET':
        return render_template('buy_pass.html')
        
    city = request.form.get('city')
    pass_type = request.form.get('pass_type')
    category = request.form.get('category')
    proof = request.files.get('proof_document')
    
    if category in ['student', 'senior'] and not proof:
        return jsonify({'error': 'Proof required'}), 400
        
    base_price = PRICES.get(city, {}).get(pass_type, 1000)
    discount = 0.7 if category == 'student' else (0.8 if category == 'senior' else 1.0)
    final_price = base_price * discount
    
    if current_user.wallet_balance < final_price:
        return jsonify({'error': 'Insufficient funds'}), 400
        
    # Process
    current_user.wallet_balance -= final_price
    
    now = datetime.utcnow()
    # Handle duration logic
    days = 1
    if pass_type == 'monthly': days = 30
    elif pass_type == 'yearly': days = 365
    
    till = now + timedelta(days=days)
    
    pid = f"PASS-{city.upper()}-{now.strftime('%Y%m%d')}-{secrets.token_hex(4).upper()}"
    
    proof_path = None
    if proof:
        fname = secure_filename(proof.filename)
        # Ensure dir
        static_proofs = os.path.join(current_app.root_path, 'static', 'proofs')
        os.makedirs(static_proofs, exist_ok=True)
        proof_path = f"static/proofs/{current_user.id}_{fname}"
        proof.save(os.path.join(current_app.root_path, proof_path))
        
    new_pass = Pass(
        pass_id=pid,
        user_id=current_user.id,
        city=city,
        pass_type=pass_type,
        category=category,
        valid_from=now,
        valid_until=till,
        price=final_price,
        proof_document_path=proof_path,
        qr_code_path=generate_qr(pid)
    )
    
    db.session.add(new_pass)
    db.session.commit()
    
    return jsonify({'success': True, 'pass': new_pass.to_dict()})

@passes_bp.route('/active')
@login_required
def get_active():
    passes = Pass.query.filter_by(user_id=current_user.id, status='active').filter(Pass.valid_until > datetime.utcnow()).all()
    return jsonify({'passes': [p.to_dict() for p in passes]})
