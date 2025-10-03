def array_info(arr):
    """
    Analyzes a list and returns information about its contents.

    Args:
        arr: The input list to analyze.

    Returns:
        A list of lists containing counts, or a string if the input is empty.
    """
    # First, handle the case of an empty list
    if not arr:
        return 'Nothing in the array!'

    # Initialize counters for each type of item
    int_count = 0
    float_count = 0
    str_count = 0
    whitespace_count = 0

    # Loop through each item in the list to categorize and count it
    for item in arr:
        item_type = type(item)
        if item_type is int:
            int_count += 1
        elif item_type is float:
            float_count += 1
        elif item_type is str:
            # Check if the string is composed ONLY of whitespace
            if item.isspace():
                whitespace_count += 1
            else:
                str_count += 1

    # Compile the raw counts into a list
    counts = [len(arr), int_count, float_count, str_count, whitespace_count]

    # Use a list comprehension to replace any 0 with None
    final_counts = [count if count != 0 else None for count in counts]

    # Format the final list where each count is in its own sub-list
    result = [[count] for count in final_counts]

    return result

