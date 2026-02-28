import json
import os

def load_nutrition_data():
    base_path = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_path, "data", "nutrition.json")

    with open(file_path, "r") as json_file:
        return json.load(json_file)