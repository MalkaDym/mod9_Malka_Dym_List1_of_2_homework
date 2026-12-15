# %%
# # MCON 141 — Lists and Strings — Homework
#
# Complete only one format (.ipynb or .py). Use functions and previously taught Python constructs. No dictionaries, sets, comprehensions, lambda, regular expressions, recursion or new libraries. Use Pyzo or IDLE for required debugging. Submit your own work.
#
# Target: 120 minutes. Total: 100 points.
#
# Name: Malka Dym
# %%
# ## 1. The Guest List — 10 points / 10 min
#
# Write a function returning a new list of names with leading/trailing spaces removed and lowercase letters. Preserve order and duplicates; do not mutate the original. Print both lists and verify distinct identities using id(). Expected: ["sarah", "rachel", "leah", "rachel", "sarah", "esther"].

guests = ["  SARAH ", "Rachel", " leah ", "RACHEL ", " Sarah", "Esther"]

# Write your solution, explanation (where required), and tests here.
print(hex(id(guests)))
def test(my_list):
    new_list=[] #creating a new list because lists are immutable

    for name in my_list:
        cleaned_name= name.lower().strip()
        new_list.append(cleaned_name)
    return new_list

new_guest = test(guests)
print(test(["  SARAH ", "Rachel", " leah ", "RACHEL ", " Sarah", "Esther"]))
print(hex(id(new_guest)))

# %%
# ## 2. The Hidden Message — 15 points / 15 min
#
# Write a function returning an uppercase string made from the first character of each nonempty word. Ignore empty strings; do not mutate the original list. Expected: BELIEVE. Test at least three lists including an empty list.

words = ["bright", "eagle", "lantern", "island", "evening", "valley", "emerald"]

# Write your solution, explanation (where required), and tests here.
def upper(my_list):
    new_list=[]

    for word in my_list:
        for ch in word:
            first_upper= word.upper()
        new_list.append(first_upper[0])
    return new_list
print(upper(["bright", "eagle", "lantern", "island", "evening", "valley", "emerald"]))
print(upper(["my","amazing","little","kind","athlete"]))
print(upper(["how","amazing","puppy","pancake","yes"]))
print(upper([]))

#my solutions:['B', 'E', 'L', 'I', 'E', 'V', 'E']['M', 'A', 'L', 'K', 'A']['H', 'A', 'P', 'P', 'Y'][]
# %%
# ## 3. The Search Engine — 15 points / 20 min
#
# Write a function accepting titles and a search term. Return a new list of titles containing the term, case-insensitively. Preserve original capitalization and order; do not mutate the original. Return an empty list if no matches. Test multiple, one and zero matches. For GARDEN expect The Secret Garden, A Garden of Stars, The Midnight Garden.

titles = ["The Secret Garden", "Python Programming", "A Garden of Stars", "Learning Python", "The Midnight Garden"]
term = "GARDEN"

# Write your solution, explanation (where required), and tests here.
def find(my_list, term):
    search=[]

    for title in my_list:
        if term.lower() in title.lower():
            search.append(title)
    return search
print(find(["The Secret Garden", "Python Programming", "A Garden of Stars", "Learning Python", "The Midnight Garden"], "GARDEN") )


# %%
# ## 4. The Vocabulary Investigator — 20 points / 25 min
#
# Write a function accepting a sentence and returning lowercase words appearing exactly once, in original order. Compare case-insensitively; spaces separate words. Exclude all occurrences of repeated words. No dictionaries or sets. Expected: ["hope", "and", "joy"]. Test all unique, all repeated, mixed capitalization and empty string.

sentence = "Hope brings light and light brings joy"
def unique(sentence):
    unique_words=[]
    sentence_list= sentence.lower().split()#must lower BEFORE splitting
    for word in sentence_list:
        lowered= word.lower()
        if sentence_list.count(lowered) == 1:
            unique_words.append(lowered)
    return unique_words
print(unique("Hope brings light and light brings joy"))
print(unique("Hi there!"))
print(unique("Hi Hi Hi"))
print(unique("HeLlo"))
print(unique(""))

# Write your solution, explanation (where required), and tests here.
#my solutions: ["hope", "and", "joy"]['hi', 'there!'][]['hello'][]
# %%
# ## 5. The Mysterious Guest List — 15 points / 20 min
#
# The code should return cleaned names without mutating the original. Debug in Pyzo or IDLE: set a breakpoint inside the function, step through, observe both lists and their IDs, identify the responsible statement, explain the unexpected mutation, repair it, and write assertions verifying contents and distinct identities. Include a brief debugging explanation.
original = ["  SARAH", "Rachel  ", " LEAH "]
def clean_guests(guests):
    new_list=[]
    cleaned = guests

    for i in range(len(cleaned)):
        new_word = cleaned[i].strip().lower()
        new_list.append(new_word)
    return new_list
result= clean_guests(original)
print(hex(id(original)))
print(original)
print(hex(id(result)))
print(clean_guests(result))

assert original == ['  SARAH', 'Rachel  ', ' LEAH '], "incorrect"
assert result == ['sarah', 'rachel', 'leah'], "incorrect results"
assert id(original) != id(result), "they have the same id"
print("All asserts passed")
# Write your solution, explanation (where required), and tests here.
#unexpected mutation= the list was appending the changes to itself rather than a new list so it
# %%
# ## 6. The Word Pattern Investigator — 25 points / 30 min
#
# A palindrome reads the same forward and backward. Write a function returning a new list of palindromes, comparing case-insensitively while preserving original capitalization and order. Ignore empty strings; do not mutate the original. Construct the reversed word using a loop and string operations; no reversed() or reverse slicing. Expected: ["level", "radar", "civic", "Anna"]. Test odd/even lengths, single characters, empty strings, no matches and empty list.

words = ["level", "garden", "radar", "python", "civic", "Anna", "moon"]

def palindrome(words):
    pal_words=[]
    for word in words:
        reversed_word=""
        for letter in word:
            reversed_word = letter + reversed_word
        if word.lower()== reversed_word.lower():
            pal_words.append(word)
    return pal_words
print(palindrome(["level", "garden", "radar", "python", "civic", "Anna", "moon"]))
print(palindrome(["a"]))
print(palindrome([""]))
print(palindrome(["moon", "cute", "real", "reed", "deed"]))
# Write your solution, explanation (where required), and tests here.
#my solutions: ['level', 'radar', 'civic', 'Anna']['a']['']['deed']
