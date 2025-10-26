"""
Logo Similarity Analyzer - Flask Web Application

This Flask application provides a web interface for uploading two logo images
and computing their visual similarity using ResNet18 feature extraction.

Author: Logo Similarity Project
"""

from flask import Flask, render_template, request, jsonify
import os
import uuid
from werkzeug.utils import secure_filename
from logo_similarity import compute_similarity

# Initialize Flask app
app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Configure Flask
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE


def allowed_file(filename):
    """
    Check if the uploaded file has an allowed extension.
    
    Args:
        filename (str): Name of the uploaded file
        
    Returns:
        bool: True if file extension is allowed, False otherwise
    """
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def cleanup_files(file_paths):
    """
    Clean up uploaded files after processing.
    
    Args:
        file_paths (list): List of file paths to delete
    """
    for file_path in file_paths:
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            print(f"Warning: Could not delete file {file_path}: {e}")


@app.route('/')
def index():
    """
    Serve the main page with the logo upload form.
    
    Returns:
        str: Rendered HTML template
    """
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_and_compare():
    """
    Handle file uploads and compute logo similarity.
    
    Returns:
        dict: JSON response with similarity results
    """
    try:
        # Check if files were uploaded
        if 'logo1' not in request.files or 'logo2' not in request.files:
            return jsonify({
                'status': 'error',
                'message': 'Please upload both logo images.',
                'similarity_percentage': 0
            })
        
        logo1 = request.files['logo1']
        logo2 = request.files['logo2']
        
        # Check if files were selected
        if logo1.filename == '' or logo2.filename == '':
            return jsonify({
                'status': 'error',
                'message': 'Please select both logo images.',
                'similarity_percentage': 0
            })
        
        # Check if files have allowed extensions
        if not allowed_file(logo1.filename) or not allowed_file(logo2.filename):
            return jsonify({
                'status': 'error',
                'message': 'Invalid file format. Please upload PNG, JPG, JPEG, GIF, BMP, or WEBP images.',
                'similarity_percentage': 0
            })
        
        # Generate unique filenames to avoid conflicts
        logo1_filename = f"logo1_{uuid.uuid4().hex}_{secure_filename(logo1.filename)}"
        logo2_filename = f"logo2_{uuid.uuid4().hex}_{secure_filename(logo2.filename)}"
        
        # Save uploaded files
        logo1_path = os.path.join(app.config['UPLOAD_FOLDER'], logo1_filename)
        logo2_path = os.path.join(app.config['UPLOAD_FOLDER'], logo2_filename)
        
        logo1.save(logo1_path)
        logo2.save(logo2_path)
        
        # Compute similarity
        similarity_result = compute_similarity(logo1_path, logo2_path)
        
        # Clean up uploaded files
        cleanup_files([logo1_path, logo2_path])
        
        # Return results
        return jsonify(similarity_result)
        
    except Exception as e:
        # Clean up files in case of error
        try:
            if 'logo1_path' in locals() and os.path.exists(logo1_path):
                os.remove(logo1_path)
            if 'logo2_path' in locals() and os.path.exists(logo2_path):
                os.remove(logo2_path)
        except:
            pass
        
        return jsonify({
            'status': 'error',
            'message': f'An error occurred: {str(e)}',
            'similarity_percentage': 0
        })


@app.errorhandler(413)
def too_large(e):
    """
    Handle file too large error.
    
    Args:
        e: The error object
        
    Returns:
        dict: JSON error response
    """
    return jsonify({
        'status': 'error',
        'message': 'File too large. Maximum file size is 16MB.',
        'similarity_percentage': 0
    }), 413


@app.errorhandler(404)
def not_found(e):
    """
    Handle 404 errors.
    
    Args:
        e: The error object
        
    Returns:
        str: Error message
    """
    return "Page not found. Please go to the main page.", 404


@app.errorhandler(500)
def internal_error(e):
    """
    Handle internal server errors.
    
    Args:
        e: The error object
        
    Returns:
        dict: JSON error response
    """
    return jsonify({
        'status': 'error',
        'message': 'Internal server error. Please try again.',
        'similarity_percentage': 0
    }), 500


if __name__ == '__main__':
    print("Starting Logo Similarity Analyzer...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("Press Ctrl+C to stop the server")
    
    # Run the Flask app
    app.run(debug=True, host='127.0.0.1', port=5000)
