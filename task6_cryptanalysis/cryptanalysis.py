
import string
import math
import itertools
from collections import Counter, defaultdict

ALPHABET = string.ascii_uppercase
MOD = 36
HILL_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

# ---------------------------------------------------------
# COMMON UTILITIES
# ---------------------------------------------------------

def clean_text(text):
    return "".join(c for c in text.upper() if c in ALPHABET)


def frequency_analysis(ciphertext):
    text = clean_text(ciphertext)
    counts = Counter(text)
    total = len(text)

    print("\nLetter frequency:")
    for letter, count in counts.most_common(10):
        print(f"{letter}: {count} ({count / total:.3f})")


# ---------------------------------------------------------
# 1. CAESAR CIPHER - BRUTE FORCE
# ---------------------------------------------------------

def caesar_encrypt(text, key):
    result = ""
    for char in text:
        if char.upper() in ALPHABET:
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char
    return result


def caesar_brute_force(ciphertext):
    print("\nCAESAR BRUTE-FORCE ATTACK")
    for key in range(1, 26):
        print(f"Key {key:2}: {caesar_encrypt(ciphertext, -key)}")


# ---------------------------------------------------------
# 2. MONOALPHABETIC SUBSTITUTION - FREQUENCY / DIGRAM
# ---------------------------------------------------------

SUBSTITUTION_KEY = "QWERTYUIOPASDFGHJKLZXCVBNM"


def substitution_encrypt(text):
    result = ""
    for char in text.upper():
        if char in ALPHABET:
            result += SUBSTITUTION_KEY[ord(char) - ord('A')]
        else:
            result += char
    return result


def digram_analysis(ciphertext):
    text = clean_text(ciphertext)
    digrams = Counter(text[i:i+2] for i in range(len(text)-1))

    print("\nMost common ciphertext digrams:")
    for pair, count in digrams.most_common(10):
        print(f"{pair}: {count}")


# ---------------------------------------------------------
# 3. VIGENERE - KASISKI AND INDEX OF COINCIDENCE
# ---------------------------------------------------------

def vigenere_encrypt(text, key):
    text = clean_text(text)
    key = clean_text(key)
    result = ""

    for i, char in enumerate(text):
        p = ord(char) - 65
        k = ord(key[i % len(key)]) - 65
        result += chr((p + k) % 26 + 65)

    return result


def kasiski_examination(ciphertext):
    positions = defaultdict(list)

    for size in range(3, 6):
        for i in range(len(ciphertext) - size + 1):
            sequence = ciphertext[i:i+size]
            positions[sequence].append(i)

    distances = []

    for sequence, locations in positions.items():
        if len(locations) > 1:
            for i in range(len(locations)-1):
                distances.append(locations[i+1] - locations[i])

    print("\nKASISKI EXAMINATION")
    print("Repeated sequence distances:", distances[:20])

    factors = Counter()
    for distance in distances:
        for factor in range(2, min(distance, 20) + 1):
            if distance % factor == 0:
                factors[factor] += 1

    print("Likely key-length factors:", factors.most_common(8))


def index_of_coincidence(text):
    text = clean_text(text)
    n = len(text)

    if n < 2:
        return 0

    counts = Counter(text)
    numerator = sum(count * (count - 1) for count in counts.values())
    return numerator / (n * (n - 1))


def estimate_vigenere_key_length(ciphertext):
    print("\nINDEX OF COINCIDENCE")
    for length in range(1, 13):
        columns = [ciphertext[i::length] for i in range(length)]
        average = sum(index_of_coincidence(c) for c in columns) / length
        print(f"Key length {length:2}: Average IOC = {average:.4f}")


# ---------------------------------------------------------
# 4. COLUMNAR TRANSPOSITION - BRUTE-FORCE KEY SEARCH
# ---------------------------------------------------------

def columnar_encrypt(text, key):
    text = clean_text(text)
    columns = len(key)
    rows = math.ceil(len(text) / columns)
    padded = text.ljust(rows * columns, 'X')

    grid = [padded[i:i+columns] for i in range(0, len(padded), columns)]
    order = sorted(range(columns), key=lambda i: (key[i], i))

    return ''.join(row[col] for col in order for row in grid)


COMMON_BIGRAMS = [
    "TH", "HE", "IN", "ER", "AN", "RE", "ON", "AT",
    "EN", "ND", "TI", "ES", "OR", "TE", "OF", "ED"
]


def decrypt_columnar(ciphertext, key):
    columns = len(key)
    rows = math.ceil(len(ciphertext) / columns)
    padded_length = rows * columns
    ciphertext = ciphertext.ljust(padded_length, 'X')

    order = sorted(range(columns), key=lambda i: (key[i], i))
    grid = [[''] * columns for _ in range(rows)]

    index = 0
    for col in order:
        for row in range(rows):
            grid[row][col] = ciphertext[index]
            index += 1

    return ''.join(''.join(row) for row in grid).rstrip('X')


def bigram_score(text):
    return sum(text.count(pair) for pair in COMMON_BIGRAMS)


def columnar_brute_force(ciphertext):
    print("\nCOLUMNAR TRANSPOSITION ATTACK")
    print("Searching all 8! = 40,320 possible column orders...")

    best_score = -1
    best_key = None
    best_plaintext = None

    # HOSPITAL has eight distinct letters.
    # Search all possible column-order permutations.
    for permutation in itertools.permutations(range(8)):
        key = ''.join(chr(65 + x) for x in permutation)
        plaintext = decrypt_columnar(ciphertext, key)
        score = bigram_score(plaintext)

        if score > best_score:
            best_score = score
            best_key = key
            best_plaintext = plaintext

    print("Best candidate key:", best_key)
    print("Best candidate plaintext:", best_plaintext)
    print("Bigram score:", best_score)


# ---------------------------------------------------------
# 5. HILL CIPHER - KNOWN PLAINTEXT ATTACK
# ---------------------------------------------------------

HILL_KEY = [
    [5, 8, 17],
    [6, 9, 4],
    [2, 7, 3]
]


def matrix_multiply(a, b, modulus):
    rows = len(a)
    cols = len(b[0])
    common = len(b)

    result = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            result[i][j] = sum(
                a[i][k] * b[k][j] for k in range(common)
            ) % modulus

    return result


def determinant_3x3(m):
    return (
        m[0][0] * (m[1][1]*m[2][2] - m[1][2]*m[2][1])
        - m[0][1] * (m[1][0]*m[2][2] - m[1][2]*m[2][0])
        + m[0][2] * (m[1][0]*m[2][1] - m[1][1]*m[2][0])
    )


def inverse_3x3_mod(m, modulus):
    det = determinant_3x3(m) % modulus

    if math.gcd(det, modulus) != 1:
        raise ValueError("Matrix is not invertible modulo the alphabet size.")

    det_inverse = pow(det, -1, modulus)

    cofactors = [
        [
            m[1][1]*m[2][2] - m[1][2]*m[2][1],
            -(m[1][0]*m[2][2] - m[1][2]*m[2][0]),
            m[1][0]*m[2][1] - m[1][1]*m[2][0]
        ],
        [
            -(m[0][1]*m[2][2] - m[0][2]*m[2][1]),
            m[0][0]*m[2][2] - m[0][2]*m[2][0],
            -(m[0][0]*m[2][1] - m[0][1]*m[2][0])
        ],
        [
            m[0][1]*m[1][2] - m[0][2]*m[1][1],
            -(m[0][0]*m[1][2] - m[0][2]*m[1][0]),
            m[0][0]*m[1][1] - m[0][1]*m[1][0]
        ]
    ]

    adjugate = [list(row) for row in zip(*cofactors)]

    return [
        [(value * det_inverse) % modulus for value in row]
        for row in adjugate
    ]


def hill_known_plaintext_attack():
    print("\nHILL CIPHER - KNOWN PLAINTEXT ATTACK")

    # Three independent known plaintext blocks.
    # Their columns form the identity matrix modulo 36.
    plaintext_matrix = [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]

    ciphertext_matrix = matrix_multiply(
        HILL_KEY, plaintext_matrix, MOD
    )

    plaintext_inverse = inverse_3x3_mod(plaintext_matrix, MOD)

    recovered_key = matrix_multiply(
        ciphertext_matrix, plaintext_inverse, MOD
    )

    print("Known plaintext matrix:")
    for row in plaintext_matrix:
        print(row)

    print("Corresponding ciphertext matrix:")
    for row in ciphertext_matrix:
        print(row)

    print("Recovered Hill key:")
    for row in recovered_key:
        print(row)

    print("Original key recovered:", recovered_key == HILL_KEY)


# ---------------------------------------------------------
# MAIN EXECUTION
# ---------------------------------------------------------

def main():
    print("=" * 65)
    print("TASK 6 - CRYPTANALYSIS ATTACK DEMONSTRATIONS")
    print("=" * 65)

    sample = (
        "THE PATIENT RECORD MUST REMAIN CONFIDENTIAL "
        "AND THE HOSPITAL MUST PROTECT PATIENT INFORMATION "
    ) * 8

    # Caesar
    caesar_ciphertext = caesar_encrypt(sample, 3)
    print("\n1. CAESAR CIPHER")
    print("Ciphertext sample:", caesar_ciphertext[:80])
    caesar_brute_force(caesar_ciphertext[:80])

    # Monoalphabetic
    mono_ciphertext = substitution_encrypt(sample)
    print("\n2. MONOALPHABETIC SUBSTITUTION")
    print("Ciphertext sample:", mono_ciphertext[:80])
    frequency_analysis(mono_ciphertext)
    digram_analysis(mono_ciphertext)

    # Vigenere
    vigenere_ciphertext = vigenere_encrypt(sample, "HEALTH")
    print("\n3. VIGENERE CIPHER")
    print("Ciphertext sample:", vigenere_ciphertext[:80])
    kasiski_examination(vigenere_ciphertext)
    estimate_vigenere_key_length(vigenere_ciphertext)

    # Columnar
    columnar_ciphertext = columnar_encrypt(sample, "HOSPITAL")
    print("\n4. COLUMNAR TRANSPOSITION")
    print("Ciphertext sample:", columnar_ciphertext[:80])
    columnar_brute_force(columnar_ciphertext)

    # Hill
    hill_known_plaintext_attack()

    print("\n" + "=" * 65)
    print("CRYPTANALYSIS DEMONSTRATIONS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
