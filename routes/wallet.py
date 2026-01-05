from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from models import db, Transaction

wallet_bp = Blueprint('wallet', __name__)

@wallet_bp.route('/')
@login_required
def index():
    txns = Transaction.query.filter_by(user_id=current_user.id).order_by(Transaction.created_at.desc()).limit(20).all()
    return render_template('wallet.html', transactions=txns)

@wallet_bp.route('/topup', methods=['POST'])
@login_required
def topup():
    if request.is_json:
        amount = float(request.json.get('amount', 0))
    else:
        amount = float(request.form.get('amount', 0))
        
    if amount <= 0: 
        if request.is_json:
            return jsonify({'error': 'Invalid amount'}), 400
        else:
            return render_template('wallet.html', error="Invalid amount", transactions=[]) # simplified

    current_user.wallet_balance += amount
    
    txn = Transaction(
        user_id=current_user.id,
        amount=amount,
        type='credit',
        description='Wallet Topup',
        status='success'
    )
    db.session.add(txn)
    db.session.commit()
    
    if request.is_json:
        return jsonify({'success': True, 'new_balance': current_user.wallet_balance})
    else:
        # Redirect back to index/dashboard
        from flask import redirect, url_for
        return redirect(url_for('main.index')) 

@wallet_bp.route('/transactions')
@login_required
def transactions():
    txns = Transaction.query.filter_by(user_id=current_user.id).order_by(Transaction.created_at.desc()).limit(20).all()
    # Serialize datetime
    return jsonify({'transactions': [{'amount': t.amount, 'desc': t.description, 'date': t.created_at.isoformat()} for t in txns]})
