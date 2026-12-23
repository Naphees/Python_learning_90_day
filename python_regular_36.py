# Python Regular Expression
# A RegEx , or Regular Expression , is a sequence of chaacters that
# forms a search pattern.

import re

txt = "The rain in Spain"
x = re.search("^The.*Spain$",txt)
if x:
    print("Yes, We have a match")
else:
    print("No match")  