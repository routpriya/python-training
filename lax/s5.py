def print_vowels_in_string():
    input_string = input("Enter a string: ");
    vowels = "aeiouAEIOU";
    found = [];

    for char in input_string:
        if char in vowels and char not in found:
            found.append(char)

    if found:
        print("vowels in the string:", ", ".join(found))
    else:
        print("no vowels found in the string.")
print_vowels_in_string()
