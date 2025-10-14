from flask import Flask, request, render_template, redirect, url_for, jsonify, session
from flask_session import Session
import os
import uuid
import secrets
import string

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

    return render_template('index.html')

@app.route('/join-chat', methods=['GET'])
def join_chat():

    return render_template('join.html')


@app.route('/create-chat', methods=['POST', 'GET'])
def create_channel():
    """Create a new chat channel"""
    channel_name = request.form.get('channelName')
    channel_description = request.form.get('channelDescription', '')
    is_private = request.form.get('isPrivate') == 'true'
    channel_icon = request.files.get('channelIcon')
    
    if not channel_name:
        return jsonify({'success': False, 'error': 'Channel designation required'}), 400
    
    if not re.match(r'^[A-Za-z0-9_-]+$', channel_name):
        return jsonify({'success': False, 'error': 'Invalid channel name format'}), 400
    
    # Generate unique channel code
    channel_code = ''.join(secrets.choice(string.ascii_uppercase + string.digits) 
                          for _ in range(8)) if is_private else channel_name
    
    # Handle channel icon upload
    channel_icon_path = None
    if channel_icon and channel_icon.filename:
        if allowed_file(channel_icon.filename):
            filename = f"channel_{channel_code}_{uuid.uuid4().hex[:8]}.{channel_icon.filename.rsplit('.', 1)[1].lower()}"
            channel_icon.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            channel_icon_path = f'uploads/{filename}'
    
    # Store channel data (in production, use database)
    session['current_channel'] = {
        'code': channel_code,
        'name': channel_name,
        'description': channel_description,
        'is_private': is_private,
        'icon': channel_icon_path,
        'creator': session.get('username', 'Unknown')
    }
    
    return jsonify({
        'success': True, 
        'channelCode': channel_code,
        'message': f'Channel {channel_name} forged successfully'
    })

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