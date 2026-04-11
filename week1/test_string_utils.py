import pytest
from string_utils import *

# --- Tests for count_vowels ---
def test_count_vowels_standard():
    assert count_vowels("Hello") == 2
def test_count_vowels_empty():
    assert count_vowels("") == 0
def test_count_vowels_none_raises_error():
    with pytest.raises(TypeError):
        count_vowels(None)

# --- Tests for reverse_string ---
def test_reverse_string_standard():
    assert reverse_string("abc") == "cba"
def test_reverse_string_single_char():
    assert reverse_string("z") == "z"
def test_reverse_string_none_raises_error():
    with pytest.raises(TypeError):
        reverse_string(None)

# --- Tests for is_palindrome ---
def test_is_palindrome_simple():
    assert is_palindrome("racecar") is True
def test_is_palindrome_sentence():
    assert is_palindrome("A man a plan a canal Panama") is True
def test_is_palindrome_none_raises_error():
    with pytest.raises(TypeError):
        is_palindrome(None)

# --- Tests for word_count ---
def test_word_count_standard():
    assert word_count("Hello World") == 2
def test_word_count_spaces():
    assert word_count("   spaces   ") == 1
def test_word_count_none_raises_error():
    with pytest.raises(TypeError):
        word_count(None)

# --- Tests for capitalise_words ---
def test_capitalise_words_standard():
    assert capitalise_words("hello world") == "Hello World"
def test_capitalise_words_empty():
    assert capitalise_words("") == ""
def test_capitalise_words_none_raises_error():
    with pytest.raises(TypeError):
        capitalise_words(None)

# --- Tests for remove_duplicates ---
def test_remove_duplicates_standard():
    assert remove_duplicates("aaabbbcc") == "abc"
def test_remove_duplicates_long():
    assert remove_duplicates("aaaaa") == "a"
def test_remove_duplicates_none_raises_error():
    with pytest.raises(TypeError):
        remove_duplicates(None)