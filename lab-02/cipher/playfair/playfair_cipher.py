class PlayfairCipher:
    def __init__(self):
        pass

    def _clean_key(self, key: str) -> str:
        # Replace J with I, keep only letters, uppercase, preserve order and remove duplicates
        key = key.upper().replace('J', 'I')
        cleaned = []
        for ch in key:
            if 'A' <= ch <= 'Z' and ch not in cleaned:
                cleaned.append(ch)
        return ''.join(cleaned)

    def create_playfair_matrix(self, key: str):

        if not key.isalpha():
            raise ValueError("Key must be alphabetic")

        cleaned_key = self._clean_key(key)
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # J is merged with I
        matrix_letters = list(cleaned_key)
        for letter in alphabet:
            if letter not in matrix_letters:
                matrix_letters.append(letter)
            if len(matrix_letters) == 25:
                break
        playfair_matrix = [matrix_letters[i:i+5] for i in range(0, 25, 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        for row in range(5):
            for col in range(5):
                if matrix[row][col] == letter:
                    return row, col

    def _preprocess_plaintext(self, plain_text: str):
        # Clean text: remove non-letters, replace J with I, uppercase
        s = ''.join(ch for ch in plain_text.upper().replace('J', 'I') if 'A' <= ch <= 'Z')
        pairs = []
        i = 0
        while i < len(s):
            a = s[i]
            b = s[i+1] if i+1 < len(s) else ''
            if b == '':
                pairs.append(a + 'X')
                i += 1
            elif a == b:
                pairs.append(a + 'X')
                i += 1
            else:
                pairs.append(a + b)
                i += 2
        return pairs

    def playfair_encrypt(self, pairs, matrix):
        encrypted_text = ''
        for pair in pairs:
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])
            if row1 == row2:
                encrypted_text += matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
            elif col1 == col2:
                encrypted_text += matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
            else:
                encrypted_text += matrix[row1][col2] + matrix[row2][col1]
        return encrypted_text

    def playfair_decrypt(self, pairs, matrix):
        decrypted = ''
        for pair in pairs:
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])
            if row1 == row2:
                decrypted += matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1) % 5]
            elif col1 == col2:
                decrypted += matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
            else:
                decrypted += matrix[row1][col2] + matrix[row2][col1]
        return decrypted

    def _postprocess_decrypted(self, text: str) -> str:
        # Remove filler 'X' between duplicate letters and trailing padding X
        result = []
        i = 0
        while i < len(text):
            if i+2 < len(text) and text[i] == text[i+2] and text[i+1] == 'X':
                result.append(text[i])
                i += 2
            else:
                result.append(text[i])
                i += 1
        # If last char is 'X' (padding), remove it
        if result and result[-1] == 'X':
            result = result[:-1]
        return ''.join(result)

    # Public wrappers expected by app.py
    def encrypt_text(self, plain_text: str, key: str) -> str:
        matrix = self.create_playfair_matrix(key)
        pairs = self._preprocess_plaintext(plain_text)
        return self.playfair_encrypt(pairs, matrix)

    def decrypt_text(self, cipher_text: str, key: str) -> str:
        # Clean cipher_text and split into pairs (assume valid even length)
        s = ''.join(ch for ch in cipher_text.upper() if 'A' <= ch <= 'Z')
        pairs = [s[i:i+2] for i in range(0, len(s), 2)]
        matrix = self.create_playfair_matrix(key)
        decrypted = self.playfair_decrypt(pairs, matrix)
        return self._postprocess_decrypted(decrypted)