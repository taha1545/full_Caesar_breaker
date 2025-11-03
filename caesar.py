ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def shift_char(ch: str, key: int) -> str:
    if ch.isalpha():
        base = 'A' if ch.isupper() else 'a'
        return chr((ord(ch) - ord(base) + key) % 26 + ord(base))
    return ch

def encrypt(text: str, key: int) -> str:
    return ''.join(shift_char(ch, key) for ch in text)

def decrypt(text: str, key: int) -> str:
    return encrypt(text, -key)

def detect_key(plaintext: str, ciphertext: str) -> int:
    for p, c in zip(plaintext, ciphertext):
        if p.isalpha() and c.isalpha():
            return (ord(c.upper()) - ord(p.upper())) % 26
    raise ValueError("No alphabetic characters to detect key.")

if __name__ == "__main__":
    text = "Hello, World!"
    key = 3

    encrypted = encrypt(text, key)
    decrypted = decrypt(encrypted, key)

    print(f"Original:  {text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
