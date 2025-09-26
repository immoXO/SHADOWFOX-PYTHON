# bmi calculator

def bmi_category(height_m, weight_kg):

    if height_m <= 0:
        raise ValueError("Height must be a positive number")
    if weight_kg <= 0:
        raise ValueError("Weight must be a positive number")

    bmi = weight_kg / (height_m ** 2)   # BMI formula
    if bmi >= 30:
        category = "Obesity"
    elif bmi >= 25:
        category = "Overweight"
    elif bmi >= 18.5:
        category = "Normal"
    else:
        category = "Underweight"

    return bmi, category


def main():
    try:
        height = float(input("Enter height in meters: ").strip())
        weight = float(input("Enter weight in kilograms: ").strip())
    except ValueError:
        print("Invalid input. Please type numbers like 1.75 and 70.")
        return

    try:
        bmi, category = bmi_category(height, weight)
    except ValueError as e:
        print("Error:", e)
        return

    # Show the BMI (optional) and print only the category as required
    print(f"BMI = {bmi:.2f}")     # helpful for report (two decimal places)
    print(category)              # final required output (e.g., "Normal")


if __name__ == "__main__":
    main()
