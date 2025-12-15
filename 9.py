
word = "H4ck3r"
result = ""
for i in word:
    if i.isalpha():
        if i.isupper():
            result += i.lower()
        else:
            result += i.upper()
    else:
        result += i

print(result)
    