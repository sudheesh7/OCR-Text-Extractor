from flask import Flask, render_template, request, redirect, url_for
import os
from main import process_image

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads/'

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            # Process the uploaded image
            process_image(filepath, 'output/dialogues.txt')
            with open('output/dialogues.txt', 'r', encoding='utf-8') as f:
                dialogues = f.read().splitlines()
            return render_template('index.html', dialogues=dialogues, image_url=filepath)
    return render_template('index.html', dialogues=None, image_url=None)

if __name__ == '__main__':
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(debug=True)
