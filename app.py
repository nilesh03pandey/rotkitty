from flask import Flask, request, render_template, redirect, url_for, jsonify, session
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

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    """Check if the file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET'])
def index():
    # Check for query parameters in GET request
    username = request.args.get('username')
    profile_pic = request.args.get('profilePic')

    if username and profile_pic:
        # Verify if the profile picture exists in uploads folder
        profile_pic_path = f'uploads/{profile_pic}'
        full_path = os.path.join(app.config['UPLOAD_FOLDER'], profile_pic)
        if os.path.exists(full_path) and allowed_file(profile_pic):
            session['username'] = username
            session['profile_pic'] = profile_pic_path
            return redirect(url_for('chat'))
        else:
            # Log the error and return JSON response
            error_msg = f"Profile picture '{profile_pic}' not found in {app.config['UPLOAD_FOLDER']} or invalid format"
            print(error_msg)  # For debugging
            return jsonify({'success': False, 'error': error_msg}), 400
    
    # If no query parameters, render the index page
    return render_template('index.html')

@app.route('/join', methods=['POST'])
def join():
    username = request.form.get('username')
    profile_pic = request.files.get('profilePic')

    if not username:
        return jsonify({'success': False, 'error': 'Username is required'}), 400

    # Handle profile picture
    profile_pic_path = 'default_pics/m.jpg'  # Default
    if profile_pic and profile_pic.filename and allowed_file(profile_pic.filename):
        filename = str(uuid.uuid4()) + '.' + profile_pic.filename.rsplit('.', 1)[1].lower()
        profile_pic.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        profile_pic_path = f'uploads/{filename}'
        print(f"Uploaded profile picture to: {profile_pic_path}")
    elif profile_pic and not allowed_file(profile_pic.filename):
        return jsonify({'success': False, 'error': 'Invalid file format'}), 400

    # Store data in session
    session['username'] = username
    session['profile_pic'] = profile_pic_path

    # Redirect to index with query parameters
    return redirect(url_for('index', username=username, profilePic=os.path.basename(profile_pic_path)))


@app.route('/chat')
def chat():
    # Retrieve data from session
    username = session.get('username', 'Guest')
    profile_pic = session.get('profile_pic', 'default_pics/m.jpg')
    return render_template('chat.html', username=username, profile_pic=profile_pic)

if __name__ == '__main__':
    app.run(debug=True)