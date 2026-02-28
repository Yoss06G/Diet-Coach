def nutritional_summary(food_dict, nutrition_dict):
    """Calculate the total nutritional values for the given food items.

    The function receives a dictionary of food items (nutrition.json) with their corresponding
    quantities (in grams) and returns the total nutritional values based on
    the registered nutrition database.
    """
    calories = 0
    total_fat = 0
    protein = 0
    carbohydrate = 0
    sugars = 0 

    for food in food_dict:
        if food in nutrition_dict:
            grams_needed = food_dict[food] / 100
            calories += nutrition_dict[food]['calories'] * grams_needed
            total_fat += nutrition_dict[food]['total_fat'] * grams_needed
            protein += nutrition_dict[food]['protein'] * grams_needed
            carbohydrate += nutrition_dict[food]['carbohydrate'] * grams_needed
            sugars += nutrition_dict[food]['sugars'] * grams_needed
        else:
            return f"{food}"

    return {
        "calories": calories,
        "total_fat": total_fat,
        "protein": protein,
        "carbohydrate": carbohydrate,
        "sugars": sugars
    }