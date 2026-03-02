
import string
import secrets


class PasswordGenerator:
    def __init__(self,
                 length=12,
                 use_upper=True,
                 use_lower=True,
                 use_digits=True,
                 use_symbols=True):

        self.length = length
        self.use_upper = use_upper
        self.use_lower = use_lower
        self.use_digits = use_digits
        self.use_symbols = use_symbols

        self.character_pool = self._build_character_pool()

    def _build_character_pool(self):
        pool = ""

        if self.use_upper:
            pool += string.ascii_uppercase
        if self.use_lower:
            pool += string.ascii_lowercase
        if self.use_digits:
            pool += string.digits
        if self.use_symbols:
            pool += string.punctuation

        if not pool:
            raise ValueError("At least one character set must be selected.")

        return pool

    def generate(self):
        return ''.join(secrets.choice(self.character_pool)
                       for _ in range(self.length))