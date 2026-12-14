def check_grade():
    print("\n--- Grade Checker ---")
    try:
        score = float(input("Enter your grade (0 - 100): "))

        if score < 0 or score > 100:
            print("Invalid grade. Please enter a number between 0 and 100.")
        elif score >= 90:
            print(f"Grade: {score} - Passed (With High Honors)")
        elif score >= 75:
            print(f"Grade: {score} - Passed")
        else:
            print(f"Grade: {score} - Failed")

    except ValueError:
        print("Invalid input. Please enter a valid number.")
