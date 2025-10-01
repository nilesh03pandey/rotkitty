from flask import Flask, request, render_template, redirect, url_for, jsonify, request, session
from flask_session import Session
import os
import uuid

app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False 
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/join', methods=['POST'])
def join():
    username = request.form.get('username')
    profile_pic = request.files.get('profilePic')

    if not username:
        return jsonify({'success': False, 'error': 'Username is required'}), 400

    # Handle profile picture
    profile_pic_path = 'default_pics/m.jpg'  # Default
    if profile_pic and profile_pic.filename:
        # Generate unique filename to avoid conflicts
        filename = str(uuid.uuid4()) + '.' + profile_pic.filename.rsplit('.', 1)[1].lower()
        profile_pic.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        profile_pic_path = f'uploads/{filename}'

    # In a real app, store username and profile_pic_path in a database or session
    # For simplicity, we'll pass the username via query parameter
    return jsonify({'success': True})

@app.route('/chat')
def chat():
    username = request.args.get('username', 'Guest')
    return render_template('chat.html', username=username)

if __name__ == '__main__':
    app.run(debug=True)