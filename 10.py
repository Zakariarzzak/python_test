
word = "Password"
vowels = ["a", "e", "i", "o", "u"]
replasment =  ""

for i in word:
    for x in vowels :
        if i == x :
            i = '*'
            break
    replasment += i
print(replasment)