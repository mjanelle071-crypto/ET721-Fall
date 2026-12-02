
import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Use the same folder for saving and displaying images
UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}


def allowed_file(filename):
    return (
        '.' in filename
        and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route('/')
def index():

    images = [
        image for image in os.listdir(app.config['UPLOAD_FOLDER'])
        if allowed_file(image)
        and os.path.isfile(os.path.join(app.config['UPLOAD_FOLDER'], image))
    ]

    print("GALLERY IMAGES:", images)

    return render_template('index.html', images=images)


@app.route('/upload', methods=['POST'])
def upload_image():

    if 'image' not in request.files:
        return jsonify({'error': 'No image received'}), 400

    file = request.files['image']

    if file.filename == '':
        return jsonify({'error': 'No image selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid image type'}), 400

    filename = secure_filename(file.filename)

    save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)

    file.save(save_path)

    print("SAVED IMAGE:", save_path)
    print("IMAGE EXISTS:", os.path.exists(save_path))

    return jsonify({'message': 'Image uploaded successfully!'})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)
