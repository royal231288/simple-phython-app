import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from PIL import Image
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max file size

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        
        file = request.files['file']
        
        # If user does not select file, browser also
        # submit an empty part without filename
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            # Create a secure filename and save the file
            filename = secure_filename(file.filename)
            # Add timestamp to make filename unique
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            filename = f"{timestamp}_{filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Save the file
            file.save(filepath)
            
            # Create a thumbnail
            try:
                img = Image.open(filepath)
                img.thumbnail((200, 200))
                thumb_path = os.path.join(app.config['UPLOAD_FOLDER'], f"thumb_{filename}")
                img.save(thumb_path)
            except Exception as e:
                print(f"Error creating thumbnail: {e}")
            
            flash('File successfully uploaded')
            return redirect(url_for('upload_file'))
        else:
            flash('Allowed file types are: png, jpg, jpeg, gif')
    
    # Get list of uploaded files
    files = []
    if os.path.exists(app.config['UPLOAD_FOLDER']):
        for filename in os.listdir(app.config['UPLOAD_FOLDER']):
            if not filename.startswith('thumb_') and filename != '.gitkeep':
                files.append({
                    'original': os.path.join('uploads', filename),
                    'thumbnail': os.path.join('uploads', f'thumb_{filename}') 
                    if os.path.exists(os.path.join(app.config['UPLOAD_FOLDER'], f'thumb_{filename}'))
                    else os.path.join('uploads', filename)
                })
    
    return render_template('index.html', files=files)

if __name__ == '__main__':
    app.run(debug=True)
