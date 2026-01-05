from flask import Blueprint, request, jsonify, render_template, current_app
from flask_login import login_required, current_user
from models import db, Ticket, Station
from datetime import datetime, timedelta
import qrcode
import secrets
import os

tickets_bp = Blueprint('tickets', __name__)

def calculate_fare(from_station, to_station, city):
    # Simplified fare logic
    try:
        dist = abs(from_station.id - to_station.id)
        if dist <= 2: return 10
        elif dist <= 5: return 15
        elif dist <= 10: return 20 
        else: return 30
    except:
        return 30

def generate_qr_code(data):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    filename = f"qr_{data}.png"
    # Ensure directory exists
    static_dir = os.path.join(current_app.root_path, 'static', 'qr_codes')
    os.makedirs(static_dir, exist_ok=True)
    
    filepath = os.path.join(static_dir, filename)
    img.save(filepath)
    return f"static/qr_codes/{filename}"

@tickets_bp.route('/view')
@login_required
def view_tickets():
    # Helper to clean up expiry first? Maybe rely on scheduler.
    active = Ticket.query.filter_by(user_id=current_user.id, is_expired=False).filter(Ticket.valid_until > datetime.utcnow()).order_by(Ticket.booking_timestamp.desc()).all()
    expired = Ticket.query.filter_by(user_id=current_user.id).filter((Ticket.is_expired==True)|(Ticket.valid_until<=datetime.utcnow())).order_by(Ticket.booking_timestamp.desc()).limit(20).all()
    return render_template('active_tickets.html', active_tickets=active, expired_tickets=expired)

@tickets_bp.route('/book', methods=['GET', 'POST'])
@login_required
def book_ticket():
    if request.method == 'GET':
        return render_template('book_ticket.html', now=datetime.utcnow())
    
    try:
        data = request.get_json()
        from_id = data.get('from_station_id')
        to_id = data.get('to_station_id')
        city = data.get('city')
        
        if not from_id or not to_id or not city:
            return jsonify({'error': 'Missing required fields'}), 400
        
        from_st = Station.query.get(from_id)
        to_st = Station.query.get(to_id)
        
        if not from_st or not to_st:
            return jsonify({'error': 'Invalid stations'}), 400
            
        fare = calculate_fare(from_st, to_st, city)
        
        if current_user.wallet_balance < fare:
            return jsonify({'error': f'Insufficient balance. Need ₹{fare}, have ₹{current_user.wallet_balance}'}), 400
            
        # Deduct fare
        current_user.wallet_balance -= fare
        
        # Create ticket
        ticket_num = f"TKT-{city.upper()}-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{secrets.token_hex(3).upper()}"
        ticket = Ticket(
            ticket_number=ticket_num,
            user_id=current_user.id,
            from_station_id=from_id,
            to_station_id=to_id,
            city=city,
            fare=fare,
            valid_from=datetime.utcnow(),
            valid_until=datetime.utcnow() + timedelta(minutes=30),
            passengers=1
        )
        
        qr_path = generate_qr_code(ticket_num)
        ticket.qr_code_path = qr_path
        
        # Create transaction record
        from models import Transaction
        txn = Transaction(
            transaction_id=f"TXN-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{secrets.token_hex(2).upper()}",
            user_id=current_user.id,
            amount=fare,
            type='debit',
            description=f'Ticket Booking {ticket_num}',
            status='success'
        )
        
        db.session.add(ticket)
        db.session.add(txn)
        db.session.commit()
        
        return jsonify({'success': True, 'ticket': ticket.to_dict()})
    
    except Exception as e:
        db.session.rollback()
        print(f"Booking error: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Booking failed: {str(e)}'}), 500

@tickets_bp.route('/active')
@login_required
def get_active():
    tickets = Ticket.query.filter_by(user_id=current_user.id, is_expired=False).filter(Ticket.valid_until > datetime.utcnow()).all()
    return jsonify({'tickets': [t.to_dict() for t in tickets]})

@tickets_bp.route('/expired')
@login_required
def get_expired():
    # Only show last 20 expired
    tickets = Ticket.query.filter_by(user_id=current_user.id).filter(
        (Ticket.is_expired == True) | (Ticket.valid_until <= datetime.utcnow())
    ).order_by(Ticket.booking_timestamp.desc()).limit(20).all()
    return jsonify({'tickets': [t.to_dict() for t in tickets]})
