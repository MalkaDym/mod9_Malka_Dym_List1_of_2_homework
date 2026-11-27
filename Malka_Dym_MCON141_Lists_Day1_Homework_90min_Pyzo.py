# -*- coding: utf-8 -*-
"""MCON 141 — Lists Workout: Homework (Pyzo / IDLE edition).
Same nine questions, starter code, and point values as the notebook.
Complete the TODO sections and submit this .py file.
Run the entire file to test your work.
"""

# ========================================================================
# MCON 141 — Lists Workout: Homework
# Estimated time: 90 minutes · Total: 100 points
#
# Practice the Day 1 list skills: list creation, indexing, len(), membership, .append(), .remove(), .copy(), and for loops. You may work in Jupyter/Colab or Pyzo. No list comprehensions, dictionaries, slicing, sort(), or pop() required.
#
# Complete each TODO cell yourself. Run every cell and check your work. Do not overwrite the given starting lists unless instructed. Test an ordinary case and an edge case. A function should return a result when asked; do not substitute print() for return.
#
# Submission: Save and submit this completed .py file. You may use Pyzo or IDLE.
# ========================================================================


# ========================================================================
# 1. First look: indexing and length (10 points)
# Predict the output *before* running the cell. Write your prediction in a comment. Then run it. Explain why the last valid positive index is one less than len().
# ========================================================================


candies = ["lime", "pink", "blue", "gold"]
# TODO: Predict the four outputs below in comments.
print(candies[0]) #lime
print(candies[2]) #blue
print(candies[-1]) #gold
print(len(candies)) #4
# TODO: Explain the final valid positive index in a comment.
#The index of a list always begins at 0 unless specified so this list will be 0,1,2,3. The length of the list is still 4 since there are 4 items in the list ranging from positions 0-3.

# ========================================================================
# 2. Build a list from scratch (10 points)
# Create an empty snacks list. Use .append() to add exactly four snack names. Print the first item, last item, and number of items. Do not start with a prefilled list.
# ========================================================================


# TODO: create snacks = [] and append four items
# TODO: print first, last, and length
snacks = []
snacks.append("cookies")
snacks.append("chocolate")
snacks.append("chips")
snacks.append("cake")
print(snacks[0])
print(snacks[-1])
print(len(snacks))
# ========================================================================
# 3. Membership and removal (10 points)
# Complete remove_guest(guests, name). If name is present, remove one occurrence and return True. Otherwise leave the list unchanged and return False. The function modifies the supplied list; do not create a replacement list.
# ========================================================================


def remove_guest(guests, name):
    if name in guests:
       names.remove(name)
       return True
    else:
        return False


names = ["Ada", "Maya", "Ada", "Leah"]
print(remove_guest(names, "Ada"))   # Expected: True
print(names)                        # Expected: ['Maya', 'Ada', 'Leah']
print(remove_guest(names, "Zoe"))   # Expected: False


# ========================================================================
# 4. Count without using .count() (10 points)
# Write count_color(colors, target) using a for loop and an accumulator. Return how many times target appears. Handle an empty list.
# ========================================================================

#we did not learn how to use an accumulator with lists

def count_color(colors, target):
    count = 0
    for color in colors:
        if color == target:
            count += 1

    return count




print(count_color(["red", "blue", "red", "green"], "red")) # 2
print(count_color([], "red")) # 0


# ========================================================================
# 5. Create a filtered list (10 points)
# Write long_names(names, minimum) that builds and returns a new list of names with at least minimum characters. Use an empty list, for, if, and .append(). Keep the original list unchanged.
# ========================================================================


def long_names(names, minimum):
    new_list=[]
    for name in names:
        if len(name)>= minimum:
            new_list.append(name)
    return new_list


original = ["Jo", "Amira", "Sam", "Rachel"]
print(long_names(original, 5))  # ['Amira', 'Rachel']
print(original)                # Should still contain all four names


# ========================================================================
# 6. Safely remove items while traversing (15 points)
# Write remove_expired(items, expired) to remove all occurrences of any expired item from items. You must use for item in items.copy() and .remove(); do not use a list comprehension. Return the number removed. Explain in a comment why iterating over items directly can skip elements.
# ========================================================================
#iterating can sometimes miss an item on a list because every time you remove items, every remaining item on the list receives a new position. If your loop has already passed that position in the index the newest item in that position will be overlooked.

def remove_expired(items, expired):
    removed= 0
    for item in items.copy():
        if item == expired:
            items.remove(item)
            removed+= 1
    return removed

stock = ["milk", "bread", "milk", "apple", "milk"]
print(remove_expired(stock, "milk"))  # 3
print(stock)                          # ['bread', 'apple']


# ========================================================================
# 7. Candy Waves: create a wave (10 points)
# Complete make_wave(number) so it returns a list containing number candy labels. Use range() and .append(). Each label should be the string "candy". For zero, return an empty list.
# ========================================================================


def make_wave(number):
    wave=[]
    for i in range(number):
       wave.append('candy')

    return wave

print(make_wave(3))  # ['candy', 'candy', 'candy']
print(make_wave(0))  # []


# ========================================================================
# 8. Candy Waves: update inventory (15 points)
# Complete process_catches(active, caught). For each name in caught, remove one matching candy from active if it exists; otherwise ignore it. Return the number successfully removed. active is changed in place. The caught list should not change.
# ========================================================================


def process_catches(active, caught):
    remove= 0
    for item in caught:
        if item in active:
            active.remove(item)
            remove+=1
        else:
            continue
    return remove


active = ["pink", "blue", "pink", "green"]
caught = ["pink", "gold", "pink"]
print(process_catches(active, caught))  # 2
print(active)                            # ['blue', 'green']
print(caught)                            # unchanged


# ========================================================================
# 9. Debugging detective (10 points)
# The program below intends to remove every "bad" value, but it skips some. Do not change the starting list. Write a corrected version underneath using .copy() and explain the bug in 1–2 sentences.
# ========================================================================


values = ["bad", "bad", "good", "bad", "bad"]
# Problematic version (read first; you may run it):
# for value in values:
#     if value == "bad":
#         values.remove(value)

for value in values.copy():
    if value == "bad":
       values.remove(value)

print(values)
# TODO: explanation
#Working off a previous list can sometimes miss an item on that list since every time you remove items, every remaining item on the list receives a new position. If your loop has already passed that position in the index the newest item in that position will be overlooked.If you copy the list then it will not skip items on the list.


# ========================================================================
# Final reflection (ungraded)
# In 2–3 sentences: Why was a list necessary for Candy Waves? What is the difference between candies.append(new_candy) and changing the position of a Turtle already stored in candies?
# ========================================================================


# TODO: Write your response as comments.
#A list was necessary so you can store, modify and easily access the information. Candies.append(new_candy) adds new_candy to the list of candies, while changing the position of a Turtle previously stored mutates the list by rearranging each items index.
