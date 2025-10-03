def get_grade_message(grade):
    """
    Returns a letter grade and a corresponding message based on a numeric score.
    """
    if grade >= 90:
        return "Letter Grade: A\nLooks like your parents were right to keep the pregnancy! 🎉"
    elif grade >= 80:
        return "Letter Grade: B\nI bet it just kills you, doesn't it? You'll never be as good as your sister! 😤"
    elif grade >= 70:
        return "Letter Grade: C\nGet used to mediocrity...looks like you'll be here awhile. 😐"
    elif grade >= 60:
        return "Letter Grade: D\nI mean, why even bother? Just quit college and pursue that influencer career. 📉"
    else:
        return "Letter Grade: F\nIs it too late to get a refund on tuition? Because this is either a scam or you are really dumb. 💀"

def weighted_grade_calculator():
    """
    Calculates a final grade based on user-provided scores and weights for different categories.
    """
    print("--- Welcome to the Weighted Grade Calculator! ---")
    print("Enter your grade categories one by one.")
    
    categories = []
    total_weight = 0.0

    # --- Input Loop to Gather Grades and Weights ---
    while True:
        category_name = input("\nEnter category name (e.g., 'Homework', or press Enter to finish): ")
        # If the user just presses Enter (providing no name), the loop stops.
        if not category_name:
            break

        # This inner loop asks for the grade until a valid number is entered.
        while True:
            try:
                grade = float(input(f"Enter your grade for {category_name} (0-100): "))
                break
            except ValueError:
                print("Invalid input. Please enter a number for the grade.")

        while True:
            try:
                weight = float(input(f"Enter the weight for {category_name} (e.g., 20 for 20%): "))
                break
            except ValueError:
                print("Invalid input. Please enter a number for the weight.")
        
        categories.append({'name': category_name, 'grade': grade, 'weight': weight})
        # Adds the weight from this category to the running total.
        total_weight += weight

    # --- Calculation and Results ---
    # After the loop, checks if the user entered any categories at all.
    if not categories:
        print("\nNo categories entered. Exiting.")
        return

    # Initializes the variable for the final calculated grade.
    final_grade = 0.0
    print("\n--- Calculating Final Grade ---")
    for category in categories:
        final_grade += category['grade'] * (category['weight'] / 100)

    print(f"\nYour final weighted grade is: {final_grade:.2f}")
    print(f"The weights you entered add up to: {total_weight}%")

    if total_weight != 100:
        print("\n⚠️ Warning: The total weight of your categories does not equal 100%.")
        print("   The calculated grade is based on the weights you provided.")

    # --- Display the final grade message ---
    grade_message = get_grade_message(final_grade)
    print(f"\n{grade_message}")

# Run the main function
weighted_grade_calculator()