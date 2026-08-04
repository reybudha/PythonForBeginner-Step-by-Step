# Regular Expressions in Python

import re
# 
pattern = r'[A-Z]+yclone'
text = '''An audio version of the English Wikipedia article about the Apollo 11 as of November 2021.
Apollo 11 (July 1624, 1969) cyclone , Dyclone was the fifth crewed flight in the United States Apollo program and the first spaceflight to land humans on the Moon. Commander Neil Armstrong and Lunar Module Pilot Edwin "Buzz" Aldrin landed the Lunar Module Eagle on July 20 at 20:17 UTC, and Armstrong became the first person to step onto the surface about six hours later, at 02:56 UTC on July 21. Aldrin joined him 19 minutes afterward, and together they spent about two and a half hours exploring the site they had named Tranquility Base upon landing.   Problems playing the file?'''


match = re.search(pattern, text)
print(match)

# []  Represent a character class
# ^   Matches the beginning
# $   Matches the end
# .   Matches any character except newline
# ?   Matches zero or one occurrence.
# |   Means OR (Matches with any of the characters
#     separated by it.
# *   Any number of occurrences (including 0 occurrences)
# +   One or more occurrences
# {}  Indicate number of occurrences of a preceding RE 
#     to match.
# ()  Enclose a group of REs

matchs = re.finditer(pattern,text)
for match in matchs:
    print(match.span())
    print(type(match.span()))
    print(text[match.span()[0]:match.span()[1]])


# To know about more sarch docs.python 