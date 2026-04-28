# Strings
f = "Hello"
s = "world"

r = f +" "+ s

print(r)

t = "Python Programming"
print(t[0:6])
print(t[-11:])

n = "Alice"
a = 25
print(f"My name is {n} and I am {a} years old.")

#split
se = "Python is fun"
wo = se.split()
print(wo)

#join
new_se = "|".join(wo)
print(new_se)

tx = "I love Java"
updated_tx = tx.replace("java","Python")
print(updated_tx)

me = "    Hello, world   "
cle_txt = me.strip()
print(cle_txt)

import re
txt1 = "Contact me at 123-456-7898"
digits = re.findall(r"\d+", txt1)
up_txt1 = re.sub(r"\d","X",txt1)
print(digits)
print(up_txt1)

# Create a Text Cleaner
