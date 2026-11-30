#Reverse a string
s = input()
s1 = list(s)
i = 0
j = len(s1) - 1
while i < j:
    s1[i],s1[j] = s1[j],s1[i]
    i += 1
    j -= 1
print("".join(s1))

#Valid Palindrome
s = input()
words = [ch.lower() for ch in s if ch.isalnum()]
i = 0
j = len(words) - 1
while i < j:
    if words[i] != words[j]:
        print(False)
        break
    i += 1
    j -= 1
else:
    print(True)


