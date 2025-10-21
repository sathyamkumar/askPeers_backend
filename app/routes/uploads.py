import os
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from werkzeug.utils import secure_filename

bp = Blueprint('uploads', __name__)

# Folder to store uploaded files on the server
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf', 'docx', 'txt'}

# Create the folder if not exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@bp.route('/', methods=['POST'])
@jwt_required()
def upload():
    """
    Upload file and store it locally in /uploads folder
    """
    if 'file' not in request.files:
        return jsonify({'msg': 'No file part in request'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'msg': 'No selected file'}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        file_url = f"/uploads/{filename}"  # accessible if static serving is configured
        return jsonify({'msg': 'File uploaded successfully', 'filename': filename, 'path': file_url}), 201

    return jsonify({'msg': 'Invalid file type'}), 400
