from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required
from models import User, db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            flash('Logged in successfully', 'success')
            return redirect(url_for('main.index'))
        flash('Invalid credentials', 'danger')
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        phone = request.form.get('phone')
        
        if User.query.filter((User.username==username) | (User.email==email)).first():
            flash('Username or Email taken', 'danger')
            return redirect(url_for('auth.register'))
            
        u = User(username=username, email=email, phone=phone, wallet_balance=0.0)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        
        login_user(u)
        flash('Welcome!', 'success')
        return redirect(url_for('main.index'))
    return render_template('register.html')

@auth_bp.route('/logout')
def logout():
    logout_user()
    flash('Logged out', 'info')
    return redirect(url_for('auth.login'))
