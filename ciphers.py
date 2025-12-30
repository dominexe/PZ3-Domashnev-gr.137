class CaesarCipher:
    def __init__(self, shift):
        self.shift = shift

    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __set__(self, instance, value):
        instance.__dict__[self.name] = value

    def __get__(self, instance, owner):
        text = instance.__dict__.get(self.name, "")
        encrypted = ""
        decrypted = ""
        for ch in text:
            if ch.isalpha():
                base = ord('a') if ch.islower() else ord('A')
                encrypted += chr((ord(ch) - base + self.shift) % 26 + base)
                decrypted += chr((ord(ch) - base - self.shift) % 26 + base)
            else:
                encrypted += ch
                decrypted += ch
        return encrypted, decrypted

class AtbashCipher:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __set__(self, instance, value):
        instance.__dict__[self.name] = value

    def __get__(self, instance, owner):
        text = instance.__dict__.get(self.name, "")
        encrypted = ""
        for ch in text:
            if ch.isalpha():
                if ch.islower():
                    encrypted += chr(ord('z') - (ord(ch) - ord('a')))
                else:
                    encrypted += chr(ord('Z') - (ord(ch) - ord('A')))
            else:
                encrypted += ch
        return encrypted

class Message():
    caesar = CaesarCipher(3)
    atbash = AtbashCipher()