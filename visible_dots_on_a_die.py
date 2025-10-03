def visible_dots(numOfSides, topNum):
    """
    Calculates the total number of visible dots on a rolled die.
    """

    # Step 1: Calculate the total sum of dots on all faces using math shortcut.
    total_dots = numOfSides * (numOfSides + 1) / 2

    # Step 2: Calculate the number of dots on the hidden, bottom face.
    # The rule is: topNum + bottomNum = numOfSides + 1
    bottomNum = (numOfSides + 1) - topNum

    # Step 3: The visible dots are the total minus the hidden ones.
    # Must cast to int because the division in Step 1 creates a float.
    return int(total_dots - bottomNum)

