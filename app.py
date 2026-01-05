from flask import Flask
from config import Config
from extensions import db, login_manager, mail, scheduler
from models import User, Ticket
from datetime import datetime

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize Extensions
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    # scheduler.init_app(app) # Removed invalid call
    
    # Scheduler Job for Auto-Expiry (Commented out for debug)
    # from models import Ticket
    # def expire_tickets():
    #     with app.app_context():
    #         expired = Ticket.query.filter(Ticket.is_expired==False, Ticket.valid_until <= datetime.utcnow()).all()
    #         for t in expired:
    #             t.is_expired = True
    #         db.session.commit()
    #         if expired:
    #             print(f"Expired {len(expired)} tickets")
    
    # if not scheduler.running:
    #    scheduler.add_job(expire_tickets, 'interval', minutes=1)
    #    scheduler.start()
    
    login_manager.login_view = 'auth.login'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register Blueprints
    from routes.auth import auth_bp
    from routes.location import location_bp
    from routes.tickets import tickets_bp
    from routes.passes import passes_bp
    from routes.wallet import wallet_bp
    from routes.main import main_bp
    
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(location_bp, url_prefix='/location')
    app.register_blueprint(tickets_bp, url_prefix='/tickets')
    app.register_blueprint(passes_bp, url_prefix='/passes')
    app.register_blueprint(wallet_bp, url_prefix='/wallet')
    app.register_blueprint(main_bp)

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
        # Check if stations exist, if not run seed
        db.create_all()
            
    app.run(debug=True, port=5000)
