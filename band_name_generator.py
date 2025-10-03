def band_name_generator(noun):
    if noun[0] == noun[-1]:
    # This code only runs IF the first and last letters are the same.
        return noun.capitalize() + noun[1:]
    else:
        return f"The {noun.capitalize()}"

print(band_name_generator("apple"))  # Should return "The Apple"
print(band_name_generator("buttmuskrat")) # Should return "The Buttmuskrat"
print(band_name_generator("alaska")) # Should return "Alaskalaska"
print(band_name_generator("poop"))  # Should return "Poopoop"