
# Task 4: Vigenere Cipher
# Secure Healthcare Record Exchange

def encrypt(plaintext, key):
    ciphertext = ""
    key = key.upper()
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            encrypted = (ord(char) - ord('A') + shift) % 26
            ciphertext += chr(encrypted + ord('A'))
            key_index += 1
        else:
            ciphertext += char

    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""
    key = key.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            decrypted = (ord(char) - ord('A') - shift) % 26
            plaintext += chr(decrypted + ord('A'))
            key_index += 1
        else:
            plaintext += char

    return plaintext


plaintext = "PATIENTRECORDSNEEDSECURETRANSFER"
key = "HEALTH"

ciphertext = encrypt(plaintext, key)
decrypted_text = decrypt(ciphertext, key)

print("VIGENERE CIPHER")
print("-" * 45)
print("Original Message :", plaintext)
print("Encryption Key   :", key)
print("Encrypted Message:", ciphertext)
print("Decrypted Message:", decrypted_text)
