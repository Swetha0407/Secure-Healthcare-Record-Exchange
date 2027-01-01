
import itertools
from collections import Counter

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

SUBSTITUTION_KEY = "QWERTYUIOPASDFGHJKLZXCVBNM"
TRANSPOSITION_KEY = "HOSPITAL"

PLAINTEXT = (
    "PATIENT RECORDS MUST BE PROTECTED DURING EXCHANGE BETWEEN "
    "THE CENTRAL HOSPITAL AND SATELLITE CLINICS. MEDICAL REPORTS "
    "PRESCRIPTIONS AND BILLING INFORMATION REQUIRE CONFIDENTIALITY "
    "AND INTEGRITY. SECURE COMMUNICATION PREVENTS UNAUTHORIZED "
    "ACCESS AND HELPS MAINTAIN PATIENT SAFETY."
)


# --------------------------------------------------
# 1. TEXT PROCESSING
# --------------------------------------------------

def clean_text(text):
    return "".join(ch for ch in text.upper() if ch.isalpha())


# --------------------------------------------------
# 2. MONOALPHABETIC SUBSTITUTION
# --------------------------------------------------

def substitution_encrypt(text):
    mapping = dict(zip(ALPHABET, SUBSTITUTION_KEY))
    return "".join(mapping[ch] for ch in clean_text(text))


def substitution_decrypt(text):
    reverse_mapping = {
        cipher: plain
        for plain, cipher in zip(ALPHABET, SUBSTITUTION_KEY)
    }
    return "".join(reverse_mapping[ch] for ch in text)


# --------------------------------------------------
# 3. COLUMNAR TRANSPOSITION
# --------------------------------------------------

def columnar_encrypt(text, key):
    text = clean_text(text)
    columns = len(key)

    # Pad the final row to complete the rectangle
    padding = (-len(text)) % columns
    text += "X" * padding

    rows = len(text) // columns

    grid = [
        text[i:i + columns]
        for i in range(0, len(text), columns)
    ]

    # Read columns in alphabetical order of key letters
    order = sorted(range(columns), key=lambda i: key[i])

    ciphertext = ""

    for col in order:
        for row in range(rows):
            ciphertext += grid[row][col]

    return ciphertext


def columnar_decrypt(ciphertext, key):
    columns = len(key)
    rows = len(ciphertext) // columns

    grid = [[""] * columns for _ in range(rows)]

    order = sorted(range(columns), key=lambda i: key[i])

    index = 0

    for col in order:
        for row in range(rows):
            grid[row][col] = ciphertext[index]
            index += 1

    plaintext = ""

    for row in grid:
        plaintext += "".join(row)

    return plaintext


# --------------------------------------------------
# 4. LETTER FREQUENCY ANALYSIS
# --------------------------------------------------

def letter_frequency(text):
    letters = clean_text(text)
    total = len(letters)

    counts = Counter(letters)

    return {
        letter: round(counts[letter] / total * 100, 2)
        for letter in ALPHABET
    }


def display_frequency(title, text):
    print("\n" + title)

    frequencies = letter_frequency(text)

    for letter, percentage in frequencies.items():
        if percentage > 0:
            print(f"{letter}: {percentage}%")


# --------------------------------------------------
# 5. DIGRAM ANALYSIS
# --------------------------------------------------

def digram_frequency(text):
    text = clean_text(text)

    digrams = [
        text[i:i + 2]
        for i in range(len(text) - 1)
    ]

    return Counter(digrams).most_common(10)


def display_digrams(title, text):
    print("\n" + title)

    for digram, count in digram_frequency(text):
        print(f"{digram}: {count}")


# --------------------------------------------------
# 6. BRUTE-FORCE ATTACK COMPARISON
# --------------------------------------------------

COMMON_BIGRAMS = [
    "TH", "HE", "IN", "ER", "AN",
    "RE", "ON", "AT", "EN", "ND",
    "TI", "ES", "OR", "TE", "OF"
]


def english_score(text):
    score = 0

    for bigram in COMMON_BIGRAMS:
        score += text.count(bigram)

    return score


def decrypt_with_order(ciphertext, order):
    columns = len(order)
    rows = len(ciphertext) // columns

    grid = [[""] * columns for _ in range(rows)]

    index = 0

    for col in order:
        for row in range(rows):
            grid[row][col] = ciphertext[index]
            index += 1

    return "".join("".join(row) for row in grid)


def brute_force_transposition(ciphertext, title):

    print("\n" + title)

    best_score = -1
    best_candidate = ""

    # Test all 8! possible column orders
    for permutation in itertools.permutations(range(8)):

        candidate = decrypt_with_order(
            ciphertext, permutation
        )

        score = english_score(candidate)

        if score > best_score:
            best_score = score
            best_candidate = candidate

    print("Best candidate:", best_candidate)
    print("English bigram score:", best_score)

    return best_candidate


def compare_attacks(transposition_cipher, product_cipher, original):

    # Attack 1: Standalone transposition
    transposition_candidate = brute_force_transposition(
        transposition_cipher,
        "ATTACK ON TRANSPOSITION-ONLY CIPHER"
    )

    # Attack 2: Combined product cipher
    product_candidate = brute_force_transposition(
        product_cipher,
        "ATTACK ON COMBINED PRODUCT CIPHER"
    )

    print("\nATTACK COMPARISON")

    print(
        "Transposition plaintext recovered:",
        transposition_candidate.rstrip("X") == original
    )

    print(
        "Product plaintext recovered:",
        product_candidate.rstrip("X") == original
    )


# --------------------------------------------------
# 7. MAIN EXPERIMENT
# --------------------------------------------------

def main():

    original = clean_text(PLAINTEXT)

    # Individual encryption schemes
    substitution_cipher = substitution_encrypt(original)

    transposition_cipher = columnar_encrypt(
        original, TRANSPOSITION_KEY
    )

    # Product cipher: substitution followed by transposition
    product_cipher = columnar_encrypt(
        substitution_cipher, TRANSPOSITION_KEY
    )

    # Decryption
    substitution_recovered = substitution_decrypt(
        substitution_cipher
    )

    transposition_recovered = columnar_decrypt(
        transposition_cipher, TRANSPOSITION_KEY
    )

    product_intermediate = columnar_decrypt(
        product_cipher, TRANSPOSITION_KEY
    )

    product_recovered = substitution_decrypt(
        product_intermediate
    )

    # Remove padding from transposition results
    transposition_recovered = transposition_recovered[:len(original)]
    product_recovered = product_recovered[:len(original)]

    print("=" * 65)
    print("TASK 7: TRANSPOSITION AND PRODUCT CIPHER EVALUATION")
    print("=" * 65)

    print("\nORIGINAL PLAINTEXT:")
    print(original)

    print("\nMONOALPHABETIC SUBSTITUTION:")
    print(substitution_cipher)

    print("\nCOLUMNAR TRANSPOSITION:")
    print(transposition_cipher)

    print("\nCOMBINED PRODUCT CIPHER:")
    print(product_cipher)

    print("\nDECRYPTION VERIFICATION")
    print("Substitution correct:", substitution_recovered == original)
    print("Transposition correct:", transposition_recovered == original)
    print("Product cipher correct:", product_recovered == original)

    # Letter-frequency comparison
    display_frequency("ORIGINAL LETTER FREQUENCY", original)

    display_frequency(
        "SUBSTITUTION LETTER FREQUENCY",
        substitution_cipher
    )

    display_frequency(
        "TRANSPOSITION LETTER FREQUENCY",
        transposition_cipher
    )

    display_frequency(
        "PRODUCT CIPHER LETTER FREQUENCY",
        product_cipher
    )

    # Digram comparison
    display_digrams("ORIGINAL TOP DIGRAMS", original)

    display_digrams(
        "SUBSTITUTION TOP DIGRAMS",
        substitution_cipher
    )

    display_digrams(
        "TRANSPOSITION TOP DIGRAMS",
        transposition_cipher
    )

    display_digrams(
        "PRODUCT CIPHER TOP DIGRAMS",
        product_cipher
    )

    # Compare brute-force attacks
    compare_attacks(
        transposition_cipher,
        product_cipher,
        original
    )

    print("\n" + "=" * 65)
    print("EXPERIMENT COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
