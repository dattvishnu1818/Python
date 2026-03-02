import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

random.shuffle(key)

# print(f'chars: {chars}')
# print(f'key {key}')

plain_text = input("Enter a message to encrypt: ")
cipher_text = ''

for char in plain_text:
    index = chars.index(char)
    cipher_text += key[index]

print(plain_text)
print(cipher_text)