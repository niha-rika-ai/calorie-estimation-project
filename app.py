from flask import Flask, render_template, request
import os
from predict import predict_food

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/', methods=['GET', 'POST'])
def home():

    result = None
    confidence = None
    calories = None
    image_path = None

    if request.method == 'POST':

        file = request.files['file']

        if file:

            filepath = os.path.join(
                app.config['UPLOAD_FOLDER'],
                file.filename
            )

            file.save(filepath)

            result, calories, confidence = predict_food(filepath)

            image_path = filepath

    return render_template(
        'index.html',
        result=result,
        confidence=confidence,
        calories=calories,
        image_path=image_path
    )

if __name__ == '__main__':
    app.run(debug=True)