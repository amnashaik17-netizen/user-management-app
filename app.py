from flask import Flask, render_template
from models import db, User   # IMPORTANT: User imported
from routes.user_routes import user_bp
from routes.auth_routes import auth_bp

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'secret123'

db.init_app(app)

# Register routes
app.register_blueprint(user_bp, url_prefix='/api/users')
app.register_blueprint(auth_bp, url_prefix='/api/auth')

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/login')
def login():
    return render_template("login.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # Creates DB
    app.run(debug=True)