#аллфавиты
RU = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
EN = 'abcdefghijklmnopqrstuvwxyz'
class Descriptor:
    def __init__(self, cipher_type, shift=0):
        self.cipher_type = cipher_type
        self.shift = shift
    def __set_name__(self, owner, name):
        self.private_name = '_' + name
    def __get__(self, instance, owner):
        if instance is None:
            return self
        encrypted = getattr(instance, self.private_name, None)
        if encrypted is None:
            return None
        return self.decrypt(encrypted)
    def __set__(self, instance, value):
        encrypted = self.encrypt(value)
        setattr(instance, self.private_name, encrypted)
    #логика
    def encrypt(self, text):
        if self.cipher_type == 'cesar':
            return self._cesar(text, self.shift)
        elif self.cipher_type == 'atbash':
            return self._atbash(text)
    def decrypt(self, text):
        if self.cipher_type == 'cesar':
            return self._cesar(text, -self.shift)
        elif self.cipher_type == 'atbash':
            return self._atbash(text)
    #шифры
    def _cesar(self, text, shift):
        result = ''
        for char in text.lower():
            if char in RU:
                result += RU[(RU.index(char) + shift) % len(RU)]
            elif char in EN:
                result += EN[(EN.index(char) + shift) % len(EN)]
            else:
                result += char
        return result
    def _atbash(self, text):
        result = ''
        for char in text.lower():
            if char in RU:
                result += RU[-RU.index(char) - 1]
            elif char in EN:
                result += EN[-EN.index(char) - 1]
            else:
                result += char
        return result
class message:
    cesar = Descriptor('cesar', shift=3)
    atbash = Descriptor('atbash')