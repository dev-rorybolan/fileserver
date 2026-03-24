import os

from flask import Flask, render_template, request
import json
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024 * 1024 *1024
@app.route('/')
def index():
    with open('movies.json', 'r') as f:
        files = json.load(f)
    return render_template("index.html", files=files)
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'video' not in request.files:
        return "No file part", 400

    file = request.files['video']

    if file.filename == '':
        return "No selected file", 400
    file.seek(0, os.SEEK_END)
    size_in_bytes = file.tell()

    file.seek(0)
    # Save the file to the ./static/ folder
    file_path = os.path.join("./static", file.filename)
    file.save(file_path)
    with open('movies.json', 'r') as f:
        files: list[dict[str, str|float]] = json.load(f)
    files.append({"filename": file.filename, "size_gb": size_in_bytes/(1024**3)})
    with open('movies.json', 'w') as f:
        json.dump(files, f)
    return {"message": "File uploaded successfully", "path": file_path}, 200

@app.route('/upload', methods=['GET'])
def upload_page():
    return render_template('upload.html')

app.run(port=1234, debug=True)
