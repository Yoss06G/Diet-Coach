from .data_loader import load_nutrition_data
from .nutrition import nutritional_summary

def main():
    nutrition_dict = load_nutrition_data()

    result = nutritional_summary(
        {"Croissants, cheese": 150, "Orange juice, raw": 250},
        nutrition_dict
    )

    print(result)

if __name__ == "__main__":
    main()