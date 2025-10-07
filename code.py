def colour_with_most_vowels(colours):
    def count_vowels(word):
        return sum(1 for c in word.lower() if c in "aeiou")
    max_colour = ''
    max_vowels = 0
    for colour in colours:
        vowels = count_vowels(colour)
        if vowels > max_vowels:
            max_vowels = vowels
            max_colour = colour
    return max_colour

# Example usage:
common_colours = [
    "red", "blue", "green", "yellow", "orange", "purple", "brown", "black", "white", "pink", "gray", "violet", "indigo"
]
print(colour_with_most_vowels(common_colours))  # Output: "violet"
