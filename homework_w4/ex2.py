def normalize_name(text):
    """Remove extra spaces from a name and return a new string.

    split() cuts the text into words and ignores all extra spaces.
    " ".join() puts the words back together with one space between them.
    """
    words = text.split()
    return " ".join(words)


print(normalize_name(" Khanh   Weeebooooo  "))  # Nguyen Van An
print(repr(normalize_name("   ")))  # '' (an empty string)
