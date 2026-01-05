from extensions import db
from flask_login import UserMixin
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(15))
    wallet_balance = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    tickets = db.relationship('Ticket', backref='user', lazy=True)
    passes = db.relationship('Pass', backref='user', lazy=True)
    preferences = db.relationship('UserPreference', backref='user', uselist=False)
    transactions = db.relationship('Transaction', backref='user', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Station(db.Model):
    __tablename__ = 'stations'
    
    id = db.Column(db.Integer, primary_key=True)
    station_name = db.Column(db.String(100), nullable=False)
    station_code = db.Column(db.String(10), unique=True)
    city = db.Column(db.String(50), nullable=False)  # pune, nagpur, mumbai
    line_name = db.Column(db.String(50), nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    is_interchange = db.Column(db.Boolean, default=False)
    is_operational = db.Column(db.Boolean, default=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.station_name,
            'code': self.station_code,
            'city': self.city,
            'line': self.line_name,
            'lat': self.latitude,
            'lng': self.longitude,
            'interchange': self.is_interchange
        }


class Ticket(db.Model):
    __tablename__ = 'tickets'
    
    id = db.Column(db.Integer, primary_key=True)
    ticket_number = db.Column(db.String(50), unique=True, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    from_station_id = db.Column(db.Integer, db.ForeignKey('stations.id'))
    to_station_id = db.Column(db.Integer, db.ForeignKey('stations.id'))
    
    city = db.Column(db.String(50), nullable=False)
    fare = db.Column(db.Float, nullable=False)
    passengers = db.Column(db.Integer, default=1)
    
    booking_timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    valid_from = db.Column(db.DateTime, nullable=False)
    valid_until = db.Column(db.DateTime, nullable=False)
    
    is_expired = db.Column(db.Boolean, default=False)
    qr_code_path = db.Column(db.String(255))
    
    # Relationships
    from_station = db.relationship('Station', foreign_keys=[from_station_id])
    to_station = db.relationship('Station', foreign_keys=[to_station_id])
    
    def is_currently_valid(self):
        now = datetime.utcnow()
        return not self.is_expired and self.valid_until > now
    
    def time_remaining(self):
        if self.is_currently_valid():
            remaining = self.valid_until - datetime.utcnow()
            return int(remaining.total_seconds())
        return 0
    
    def to_dict(self):
        return {
            'id': self.id,
            'ticket_number': self.ticket_number,
            'from_station': self.from_station.station_name,
            'to_station': self.to_station.station_name,
            'city': self.city,
            'fare': self.fare,
            'passengers': self.passengers,
            'booking_time': self.booking_timestamp.strftime('%I:%M %p'),
            'valid_from': self.valid_from.strftime('%I:%M %p'),
            'valid_until': self.valid_until.strftime('%I:%M %p'),
            'is_expired': self.is_expired,
            'time_remaining': self.time_remaining(),
            'qr_code': self.qr_code_path
        }


class Pass(db.Model):
    __tablename__ = 'passes'
    
    id = db.Column(db.Integer, primary_key=True)
    pass_id = db.Column(db.String(50), unique=True, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    city = db.Column(db.String(50), nullable=False)
    pass_type = db.Column(db.Enum('daily', 'monthly', 'yearly', name='pass_types', create_type=False))
    category = db.Column(db.Enum('regular', 'student', 'senior', name='pass_categories', create_type=False))
    
    valid_from = db.Column(db.DateTime, nullable=False)
    valid_until = db.Column(db.DateTime, nullable=False)
    
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.Enum('active', 'expired', name='pass_status', create_type=False), default='active')
    
    proof_document_path = db.Column(db.String(255))
    qr_code_path = db.Column(db.String(255))
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def is_currently_valid(self):
        now = datetime.utcnow()
        return self.status == 'active' and self.valid_until > now
    
    def days_remaining(self):
        if self.is_currently_valid():
            remaining = self.valid_until - datetime.utcnow()
            return remaining.days
        return 0
    
    def to_dict(self):
        return {
            'pass_id': self.pass_id,
            'city': self.city,
            'pass_type': self.pass_type,
            'category': self.category,
            'valid_from': self.valid_from.strftime('%d %b %Y'),
            'valid_until': self.valid_until.strftime('%d %b %Y'),
            'days_remaining': self.days_remaining(),
            'price': self.price,
            'status': self.status,
            'qr_code': self.qr_code_path
        }


class UserPreference(db.Model):
    __tablename__ = 'user_preferences'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True)
    
    preferred_city = db.Column(db.String(50))
    last_detected_city = db.Column(db.String(50))
    gps_permission_granted = db.Column(db.Boolean, default=False)
    
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Transaction(db.Model):
    __tablename__ = 'transactions'
    
    id = db.Column(db.Integer, primary_key=True)
    transaction_id = db.Column(db.String(50), unique=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    amount = db.Column(db.Float, nullable=False)
    type = db.Column(db.String(20)) # 'credit' (topup) or 'debit' (purchase)
    description = db.Column(db.String(200)) # "Ticket Booking #123", "Wallet Topup"
    status = db.Column(db.String(20), default='success')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

