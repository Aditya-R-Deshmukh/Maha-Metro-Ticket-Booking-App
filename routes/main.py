from flask import Blueprint, render_template, request

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/success')
def success():
    msg = request.args.get('msg', 'Operation Successful')
    return render_template('success.html', message=msg)
