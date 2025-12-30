from ciphers import *
msg = Message()
msg.caesar = "Hello"

encrypted, decrypted = msg.caesar
print("Исходное слово: Hello")
print("Шифровка слова:", encrypted)
print("Дешифровка слова:", decrypted)

msg.atbash = "Hello"
encrypted = msg.atbash

print("Исходное слово: Hello")
print("Шифровка Атбашем:", encrypted)


