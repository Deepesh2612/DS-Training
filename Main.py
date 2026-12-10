# Looking inside a string

# def first_and_last(s):
#     return s[0] + s[-1]

# print(first_and_last("Python"))
# print(first_and_last("a"))


# def string_length(s):
#     count = 0
#     for i in s:
#         count += 1
#     return count
# print(string_length("hello"))
# print(string_length(""))



# def dash_join(s):
#     result = ""
#     for i in range(len(s)):
#         result = result + s[i]
#         if i < len(s) - 1:
#             result = result + "-"
#     return result

# print(dash_join("abc"))
# print(dash_join("python"))
# print(dash_join("a"))

# def clean_name(name):
#     name = name.strip()
#     name = name.split()
#     name = "_".join(name)
#     return name.title()
# print(clean_name("  asha kumar  "))
# print(clean_name("  rAVI  "))

# counting

# def count_small_letters(s, char):
#     count = 0
#     for i in s:
#         if i == char and i.islower():
#             count += 1
#     return count
    
# print(count_small_letters("banana","a")) 
# print(count_small_letters("hello","z"))  
# print(count_small_letters("Banana","b"))


# def count_digits(s):
#     count = 0
#     for i in s:
#         if i.isdigit():
#             count += 1
#     return count
# print(count_digits("abc123xy9"))
# print(count_digits("hello"))


# def count_vowels(s):
#     count = 0
#     for i in s:
#         if i.upper() in "AEIOU":
#             count += 1
#     return count
# print(count_vowels("Education"))
# print(count_vowels("rhythm"))


# def count_upper_lower(s):
#     upper_count = 0
#     lower_count = 0
#     for i in s:
#         if i.isupper():
#             upper_count += 1
#         elif i.islower():
#             lower_count += 1
#     return upper_count, lower_count
# print(count_upper_lower("Hello World"))
# print(count_upper_lower("python"))


# def count_words(s):
#     words = s.split()
#     return len(words)
# print(count_words("I love Python"))
# print(count_words("hello world"))
# print(count_words(" "))


# def digit_sum(s):
#     add = 0
#     for i in s:
#         if i.isdigit():
#             add += int(i)
#     return add
# print(digit_sum("a1b2c3"))
# print(digit_sum("xyz"))

# 3.Building a new string

# def reverse_string(s):
#     result = ""
#     for i in range(len(s) -1, -1, -1):
#       result += s[i]
#     return result
# print(reverse_string("Python"))
# print(reverse_string("a"))

# def remove_spaces(s):
#     result = " "
#     for i in s:
#         if i !=" ":
#             result += i
#             return result
# print(remove_spaces("a b c"))
# print(remove_spaces(""))

# def toggle_case(s):
#     result = ""
#     for i in s:
#         if i.isupper():
#             result += i.lower()
#         elif i.islower():
#             result += i.upper()
#         else:
#             result += i
#     return result
# print(toggle_case("Hello World"))
# print(toggle_case("aBc1"))

# def remove_vowels(s):
#     result = ""
#     for i in s:
#         if i.upper() not in "AEIOU":
#             result += i
#     return result
# print(remove_vowels("education"))
# print(remove_vowels("sky"))

# def capitalized_words(s):
#     return s.title()
# print(capitalized_words("python is fun"))
# print(capitalized_words("hELLO wORLD"))


