from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///user.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# User model
class User(db.Model):
    id            = db.Column(db.Integer, primary_key=True, autoincrement=True)
    fullname      = db.Column(db.String(100), nullable=False)
    username      = db.Column(db.String(30), nullable=False, unique=True)
    email         = db.Column(db.String(100), nullable=False, unique=True)
    password      = db.Column(db.String(255), nullable=False)  # hashed password
    date_of_birth = db.Column(db.String(30), nullable=False)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)
   
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        fullname         = request.form.get('fullname')
        username         = request.form['username']
        email            = request.form['email']
        password         = request.form['password']
        confirm_password = request.form['confirm_password']
        date_of_birth    = request.form['dob']
        
        if not username:
            return "Username is missing!"
        
         # Check password confirmation
        if password != confirm_password:
            return "Password do not match!" 
        
        # Hash the password
        hashed_password = generate_password_hash(password)
        
        new_user = User(
            fullname=fullname,
            username=username,
            email=email,
            password=hashed_password,
            date_of_birth=date_of_birth
        )

        db.session.add(new_user)
        db.session.commit()

        return "User registered successfully!"

    return render_template('home.html')

if __name__ == "__main__":
    app.run(debug=True) 
    print(request.form)
    