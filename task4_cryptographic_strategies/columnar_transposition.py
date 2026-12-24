
# Task 4: Columnar Transposition Cipher
# Secure Healthcare Record Exchange

def encrypt(plaintext, key):
    plaintext = plaintext.replace(" ", "").upper()
    columns = len(key)

    # Arrange plaintext into rows
    rows = [
        plaintext[i:i + columns]
        for i in range(0, len(plaintext), columns)
    ]

    ciphertext = ""

    # Read columns according to alphabetical key order
    order = sorted(range(columns), key=lambda i: (key[i], i))

    for col in order:
        for row in rows:
            if col < len(row):
                ciphertext += row[col]

    return ciphertext


def decrypt(ciphertext, key):
    columns = len(key)
    length = len(ciphertext)

    full_rows = length // columns
    extra_chars = length % columns

    # Determine original column lengths
    column_lengths = [
        full_rows + (1 if i < extra_chars else 0)
        for i in range(columns)
    ]

    order = sorted(range(columns), key=lambda i: (key[i], i))

    # Reconstruct columns
    column_data = {}
    position = 0

    for col in order:
        size = column_lengths[col]
        column_data[col] = ciphertext[position:position + size]
        position += size

    # Read reconstructed rows
    plaintext = ""

    for row in range(full_rows + (1 if extra_chars else 0)):
        for col in range(columns):
            if row < len(column_data[col]):
                plaintext += column_data[col][row]

    return plaintext


plaintext = "PATIENTRECORDSNEEDSECURETRANSFER"
key = "HOSPITAL"

ciphertext = encrypt(plaintext, key)
decrypted_text = decrypt(ciphertext, key)

print("COLUMNAR TRANSPOSITION CIPHER")
print("-" * 45)
print("Original Message :", plaintext)
print("Encryption Key   :", key)
print("Encrypted Message:", ciphertext)
print("Decrypted Message:", decrypted_text)
