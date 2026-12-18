import random
import string

letChar = string.ascii_letters + string.digits + string.punctuation

passLen = 12
password = ""
for i in range(passLen):
    password += random.choice(letChar)

print(password)

#List comprenssion...
# 2nd way
result = [random.choice(letChar) for i in range(passLen)]
print(result)