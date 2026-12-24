
# Task 4: Caesar Cipher
# Secure Healthcare Record Exchange

def encrypt(plaintext, key):
    ciphertext = ""

    for char in plaintext:
        if char.isalpha():
            shifted = (ord(char) - ord('A') + key) % 26
            ciphertext += chr(shifted + ord('A'))
        else:
            ciphertext += char

    return ciphertext


def decrypt(ciphertext, key):
    return encrypt(ciphertext, -key)


# Healthcare message
plaintext = "PATIENTRECORDSNEEDSECURETRANSFER"

# Encryption key
key = 3

ciphertext = encrypt(plaintext, key)
decrypted_text = decrypt(ciphertext, key)

print("CAESAR CIPHER")
print("-" * 45)
print("Original Message :", plaintext)
print("Encryption Key   :", key)
print("Encrypted Message:", ciphertext)
print("Decrypted Message:", decrypted_text)
