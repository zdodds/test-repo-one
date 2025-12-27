"""
Recursion Example: Vowel Counter

This module contains a recursive function to count vowels in a string.
"""


def count_vowels(text):
    """
    Count the number of vowels in a string using recursion.
    
    Args:
        text (str): The input string to count vowels in
        
    Returns:
        int: The number of vowels (a, e, i, o, u) in the string (case-insensitive)
        
    Examples:
        >>> count_vowels("hello")
        2
        >>> count_vowels("AEIOU")
        5
        >>> count_vowels("rhythm")
        0
        >>> count_vowels("")
        0
    """
    # Base case: empty string has no vowels
    if not text:
        return 0
    
    # Define vowels (both lowercase and uppercase)
    vowels = "aeiouAEIOU"
    
    # Recursive case: check first character and recurse on the rest
    first_char_is_vowel = 1 if text[0] in vowels else 0
    return first_char_is_vowel + count_vowels(text[1:])


def main():
    """
    Main function to demonstrate the vowel counting function.
    """
    # Test cases
    test_strings = [
        "hello",
        "WORLD",
        "Python Programming",
        "aeiou",
        "rhythm",
        "The quick brown fox jumps over the lazy dog",
        "",
        "123 !@# numbers and symbols"
    ]
    
    print("Vowel Counter - Recursive Implementation\n")
    print("=" * 50)
    
    for test_str in test_strings:
        vowel_count = count_vowels(test_str)
        print(f'String: "{test_str}"')
        print(f"Vowel count: {vowel_count}\n")


if __name__ == "__main__":
    main()
