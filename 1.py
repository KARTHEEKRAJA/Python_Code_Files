
n = [1, 2, 3, 4]
f = ["apple", "banana", "cherry"]
m = [1, "apples", True]

slicedF = f[1:3]
print(slicedF)

# Tupples
c = ("r","g","b")
singleItem = ("gl")

print(c[0])
print(c[-1])
print(singleItem[0])
# print(n[2])
# print(f[-1])
# print(m[1])

# f.append("oranges")
# f.insert(4, "banana")

# print(f)

# f.remove("banana")
# print(f)

# del f[3]
# print(f)

# f.pop()
# print(f)

#dict

s = {"name":"Alice", "age":25, "grade":"A"}
print(s["grade"])
print(s["name"])
print("age")

s["subject"] = "Math"
print(s)
s["Age"] = 45
print(s)

del s["grade"]
print(s)

s.pop("subject")
print(s)

for k,v in s.items():
    print(k,v)

# sets

s1 = {1, 2, 3}
s2 = {3, 4, 5}

#intersection
print(s1 & s2)

#union
print(s1 | s2)

#difference
print(s1 - s2)

#manipulate Data in Dictionary
p = {"name":"Alice", "age":25, "grade":"A"}
print(p)
# Add new key-value pair
p["address"] = "123 Main St"

#Update Age
p["age"] = 32

#Remove grade
if "grade" in p:
    del p["grade"]
print(p) 

# Word counter

sen = input("Enter a Sentence: ")

words = sen.split()

word_count = {}

for word in words:
    word = word.lower()
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
print(word_count)


