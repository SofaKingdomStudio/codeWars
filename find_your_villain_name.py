from datetime import date

def get_villain_name(birthday):
    """
    Generates a villain name based on the user's birthday.

    The first name is determined by the month, and the last name
    is determined by the last digit of the day.

    Args:
        birthday: A standard Python 'date' object.

    Returns:
        A string containing the generated villain name.
    """
    
    # A list to map the month (index 0-11) to the first name.
    first_names = [
        "The Evil", "The Vile", "The Cruel", "The Trashy", "The Despicable",
        "The Embarrassing", "The Disreputable", "The Atrocious", "The Twirling",
        "The Orange", "The Terrifying", "The Awkward"
    ]
    
    # A list to map the last digit of the day (index 0-9) to the last name.
    last_names = [
        "Mustache", "Pickle", "Hood Ornament", "Raisin", "Recycling Bin",
        "Potato", "Tomato", "House Cat", "Teaspoon", "Laundry Basket"
    ]
    
    # Get the first name using the month.
    # birthday.month gives a number from 1-12. We subtract 1 for the list index (0-11).
    first_name = first_names[birthday.month - 1]
    
    # Get the last name using the last digit of the day.
    # The modulo operator (%) gives us the remainder of a division.
    # Any number % 10 gives its last digit.
    last_name = last_names[birthday.day % 10]
    
    # Combine the names and return the result.
    return f"{first_name} {last_name}"

# --- Example Test ---
# Create a date object for September 15th
my_birthday = date(year=1985, month=9, day=15)

# Call the function with the date object
villain_name = get_villain_name(my_birthday)

# Print the result
print(f"A birthday of September 15th gives you the villain name: '{villain_name}'")

# Another example: May 5th
another_birthday = date(year=2011, month=10, day=2)
print(f"A birthday of May 5th gives you the villain name: '{get_villain_name(another_birthday)}'")