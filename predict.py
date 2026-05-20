import numpy as np

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

from calories import calorie_dict

model = load_model('models/food_model.keras')

class_names = [
    'burger',
    'cake',
    'donuts',
    'french_fries',
    'hot_dog',
    'ice_cream',
    'pizza',
    'salad',
    'steak',
    'sushi'
]

def predict_food(img_path):

    img = image.load_img(img_path, target_size=(224, 224))

    img_array = image.img_to_array(img)

    img_array = img_array / 255.0

    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    confidence = np.max(prediction)

    predicted_class = class_names[np.argmax(prediction)]

    # IMPORTANT PART
    if confidence < 0.60:

        return "Not Food", "N/A", round(confidence * 100, 2)

    calories = calorie_dict[predicted_class]

    return predicted_class.title(), calories, round(confidence * 100, 2)