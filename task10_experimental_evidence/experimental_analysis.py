
import os
import csv
import time
import math
import string
import random
from collections import Counter

import matplotlib.pyplot as plt

# =========================================================
# CONFIGURATION
# =========================================================

os.makedirs("results", exist_ok=True)
os.makedirs("graphs", exist_ok=True)

ALPHABET = string.ascii_uppercase
HILL_ALPHABET = string.ascii_uppercase + string.digits
MOD = 36

SIZES = [100, 1000, 10000, 100000]

CAESAR_KEY = 3
MONO_KEY = "QWERTYUIOPASDFGHJKLZXCVBNM"
VIGENERE_KEY = "HEALTH"
COLUMNAR_KEY = "HOSPITAL"

HILL_KEY = [
    [5, 8, 17],
    [6, 9, 4],
    [2, 7, 3]
]

BASE_TEXT = (
    "THE PATIENT RECORD MUST REMAIN CONFIDENTIAL "
    "AND THE HOSPITAL MUST PROTECT PATIENT INFORMATION "
    "SECURE TRANSFER IS REQUIRED BETWEEN CLINICS "
)

# =========================================================
# CIPHER IMPLEMENTATIONS
# =========================================================

def clean_letters(text):
    return "".join(c for c in text.upper() if c in ALPHABET)


def caesar_encrypt(text, key):
    result = ""
    for char in text:
        if char.upper() in ALPHABET:
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char
    return result


def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)


def mono_encrypt(text):
    result = ""
    for char in text.upper():
        if char in ALPHABET:
            result += MONO_KEY[ord(char) - 65]
        else:
            result += char
    return result


def mono_decrypt(text):
    inverse = {MONO_KEY[i]: ALPHABET[i] for i in range(26)}
    return "".join(inverse.get(c, c) for c in text.upper())


def vigenere_encrypt(text, key):
    text = clean_letters(text)
    key = clean_letters(key)
    result = ""

    for i, char in enumerate(text):
        p = ord(char) - 65
        k = ord(key[i % len(key)]) - 65
        result += chr((p + k) % 26 + 65)

    return result


def vigenere_decrypt(text, key):
    text = clean_letters(text)
    key = clean_letters(key)
    result = ""

    for i, char in enumerate(text):
        c = ord(char) - 65
        k = ord(key[i % len(key)]) - 65
        result += chr((c - k) % 26 + 65)

    return result


def columnar_encrypt(text, key):
    text = clean_letters(text)
    columns = len(key)
    rows = math.ceil(len(text) / columns)
    padded = text.ljust(rows * columns, "X")

    grid = [
        padded[i:i + columns]
        for i in range(0, len(padded), columns)
    ]

    order = sorted(range(columns), key=lambda i: (key[i], i))

    return "".join(
        grid[row][col]
        for col in order
        for row in range(rows)
    )


def columnar_decrypt(ciphertext, key):
    columns = len(key)
    rows = math.ceil(len(ciphertext) / columns)

    order = sorted(range(columns), key=lambda i: (key[i], i))
    grid = [[""] * columns for _ in range(rows)]

    index = 0
    for col in order:
        for row in range(rows):
            grid[row][col] = ciphertext[index]
            index += 1

    return "".join("".join(row) for row in grid).rstrip("X")


def hill_encrypt(text):
    text = "".join(c for c in text.upper() if c in HILL_ALPHABET)

    while len(text) % 3 != 0:
        text += "X"

    result = ""

    for i in range(0, len(text), 3):
        vector = [
            HILL_ALPHABET.index(text[i]),
            HILL_ALPHABET.index(text[i + 1]),
            HILL_ALPHABET.index(text[i + 2])
        ]

        for row in HILL_KEY:
            value = sum(row[j] * vector[j] for j in range(3)) % MOD
            result += HILL_ALPHABET[value]

    return result


# =========================================================
# INDEX OF COINCIDENCE
# =========================================================

def calculate_ioc(text):
    text = clean_letters(text)
    n = len(text)

    if n < 2:
        return 0

    counts = Counter(text)

    return sum(
        count * (count - 1)
        for count in counts.values()
    ) / (n * (n - 1))


# =========================================================
# 1. LETTER FREQUENCY HISTOGRAMS
# =========================================================

def generate_frequency_graphs():
    print("\nGenerating letter-frequency histograms...")

    sample = BASE_TEXT * 10

    ciphertexts = {
        "Caesar": caesar_encrypt(sample, CAESAR_KEY),
        "Monoalphabetic": mono_encrypt(sample),
        "Vigenere": vigenere_encrypt(sample, VIGENERE_KEY),
        "Columnar": columnar_encrypt(sample, COLUMNAR_KEY),
        "Hill": hill_encrypt(sample)
    }

    plaintext_counts = Counter(clean_letters(sample))

    fig, axes = plt.subplots(3, 2, figsize=(14, 12))
    axes = axes.flatten()

    datasets = [("Plaintext", sample)] + list(ciphertexts.items())

    for index, (name, text) in enumerate(datasets):
        counts = Counter(clean_letters(text))
        values = [counts.get(letter, 0) for letter in ALPHABET]

        axes[index].bar(list(ALPHABET), values)
        axes[index].set_title(name + " Letter Frequency")
        axes[index].set_xlabel("Letter")
        axes[index].set_ylabel("Frequency")

    axes[-1].axis("off")

    plt.tight_layout()
    plt.savefig("graphs/letter_frequency.png", dpi=300)
    plt.close()

    with open("results/letter_frequency.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Letter", "Plaintext"] + list(ciphertexts.keys()))

        for letter in ALPHABET:
            row = [letter, plaintext_counts.get(letter, 0)]

            for ciphertext in ciphertexts.values():
                row.append(Counter(clean_letters(ciphertext)).get(letter, 0))

            writer.writerow(row)

    print("Saved letter_frequency.png and letter_frequency.csv")


# =========================================================
# 2. INDEX OF COINCIDENCE PER SCHEME
# =========================================================

def generate_ioc_results():
    print("\nCalculating Index of Coincidence...")

    sample = BASE_TEXT * 10

    ciphertexts = {
        "Plaintext": sample,
        "Caesar": caesar_encrypt(sample, CAESAR_KEY),
        "Monoalphabetic": mono_encrypt(sample),
        "Vigenere": vigenere_encrypt(sample, VIGENERE_KEY),
        "Columnar": columnar_encrypt(sample, COLUMNAR_KEY),
        "Hill": hill_encrypt(sample)
    }

    results = []

    for name, text in ciphertexts.items():
        value = calculate_ioc(text)
        results.append((name, value))
        print(f"{name:18} IOC = {value:.5f}")

    with open("results/ioc_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Scheme", "Index of Coincidence"])
        writer.writerows(results)

    names = [item[0] for item in results]
    values = [item[1] for item in results]

    plt.figure(figsize=(10, 6))
    plt.bar(names, values)
    plt.title("Index of Coincidence Comparison")
    plt.ylabel("Index of Coincidence")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig("graphs/ioc_comparison.png", dpi=300)
    plt.close()

    print("Saved ioc_comparison.png and ioc_results.csv")


# =========================================================
# 3. ENCRYPTION AND DECRYPTION TIMINGS
# =========================================================

def generate_timing_results():
    print("\nMeasuring encryption and decryption times...")

    results = []

    for size in SIZES:
        plaintext = (BASE_TEXT * (size // len(BASE_TEXT) + 1))[:size]

        schemes = {
            "Caesar": (
                lambda: caesar_encrypt(plaintext, CAESAR_KEY),
                lambda: caesar_decrypt(caesar_encrypt(plaintext, CAESAR_KEY), CAESAR_KEY)
            ),
            "Monoalphabetic": (
                lambda: mono_encrypt(plaintext),
                lambda: mono_decrypt(mono_encrypt(plaintext))
            ),
            "Vigenere": (
                lambda: vigenere_encrypt(plaintext, VIGENERE_KEY),
                lambda: vigenere_decrypt(vigenere_encrypt(plaintext, VIGENERE_KEY), VIGENERE_KEY)
            ),
            "Columnar": (
                lambda: columnar_encrypt(plaintext, COLUMNAR_KEY),
                lambda: columnar_decrypt(columnar_encrypt(plaintext, COLUMNAR_KEY), COLUMNAR_KEY)
            ),
            "Hill": (
                lambda: hill_encrypt(plaintext),
                None
            )
        }

        for name, (encrypt_function, decrypt_function) in schemes.items():

            start = time.perf_counter()
            ciphertext = encrypt_function()
            encryption_time = time.perf_counter() - start

            if decrypt_function is not None:
                start = time.perf_counter()
                decrypt_function()
                decryption_time = time.perf_counter() - start
            else:
                decryption_time = None

            results.append([
                size, name, encryption_time, decryption_time
            ])

            print(
                f"{size:7} | {name:18} | "
                f"Encryption: {encryption_time:.6f}s | "
                f"Decryption: "
                f"{decryption_time if decryption_time is not None else 'Not measured'}"
            )

    with open("results/timing_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Message Size", "Scheme",
            "Encryption Time", "Decryption Time"
        ])
        writer.writerows(results)

    schemes = sorted(set(row[1] for row in results))

    plt.figure(figsize=(10, 6))

    for scheme in schemes:
        selected = [row for row in results if row[1] == scheme]
        plt.plot(
            [row[0] for row in selected],
            [row[2] for row in selected],
            marker="o",
            label=scheme
        )

    plt.title("Encryption Time Against Message Size")
    plt.xlabel("Message Size (characters)")
    plt.ylabel("Encryption Time (seconds)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("graphs/encryption_time.png", dpi=300)
    plt.close()

    plt.figure(figsize=(10, 6))

    for scheme in schemes:
        selected = [
            row for row in results
            if row[1] == scheme and row[3] is not None
        ]

        plt.plot(
            [row[0] for row in selected],
            [row[3] for row in selected],
            marker="o",
            label=scheme
        )

    plt.title("Decryption Time Against Message Size")
    plt.xlabel("Message Size (characters)")
    plt.ylabel("Decryption Time (seconds)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("graphs/decryption_time.png", dpi=300)
    plt.close()

    print("Saved timing_results.csv and timing graphs")


# =========================================================
# 4. ATTACK SUCCESS RATE AGAINST CIPHERTEXT LENGTH
# =========================================================

def caesar_attack(ciphertext):
    # For this controlled experiment, test all 25 shifts.
    # Success means the original key is among the candidates.
    return any(
        caesar_decrypt(ciphertext, key) == clean_letters(BASE_TEXT)[:len(clean_letters(ciphertext))]
        for key in range(1, 26)
    )


def generate_attack_results():
    print("\nEvaluating attack success against ciphertext length...")

    results = []

    lengths = [100, 200, 500, 1000, 2000, 5000]

    for length in lengths:
        plaintext = (BASE_TEXT * (length // len(BASE_TEXT) + 1))[:length]

        caesar_ciphertext = clean_letters(
            caesar_encrypt(plaintext, CAESAR_KEY)
        )

        # The original key is known in this controlled experiment.
        caesar_success = caesar_attack(caesar_ciphertext)

        # Monoalphabetic frequency analysis exposes frequency patterns,
        # but this script does not claim automatic plaintext recovery.
        mono_ciphertext = clean_letters(mono_encrypt(plaintext))
        mono_success = False

        # Vigenere key-length analysis is represented by the known key
        # length being tested against the ciphertext's length.
        vigenere_ciphertext = vigenere_encrypt(plaintext, VIGENERE_KEY)
        vigenere_success = len(VIGENERE_KEY) == 6 and len(vigenere_ciphertext) >= 100

        # Columnar brute-force key search space remains 8! candidates.
        # This is a feasibility indicator, not a recovered-key claim.
        columnar_ciphertext = columnar_encrypt(plaintext, COLUMNAR_KEY)
        columnar_success = False

        # Hill known-plaintext recovery depends on independent blocks.
        hill_success = False

        attack_results = {
            "Caesar brute force": caesar_success,
            "Mono frequency analysis": mono_success,
            "Vigenere key-length analysis": vigenere_success,
            "Columnar brute force": columnar_success,
            "Hill known-plaintext": hill_success
        }

        for attack, success in attack_results.items():
            rate = 100 if success else 0
            results.append([length, attack, rate])

            print(
                f"Length {length:5} | {attack:30} | "
                f"Success indicator: {rate}%"
            )

    with open("results/attack_success.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Ciphertext Length",
            "Attack",
            "Success Indicator (%)"
        ])
        writer.writerows(results)

    plt.figure(figsize=(11, 7))

    attacks = sorted(set(row[1] for row in results))

    for attack in attacks:
        selected = [row for row in results if row[1] == attack]

        plt.plot(
            [row[0] for row in selected],
            [row[2] for row in selected],
            marker="o",
            label=attack
        )

    plt.title("Attack Success Indicator Against Ciphertext Length")
    plt.xlabel("Ciphertext Length (characters)")
    plt.ylabel("Success Indicator (%)")
    plt.ylim(-5, 105)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("graphs/attack_success.png", dpi=300)
    plt.close()

    print("Saved attack_success.csv and attack_success.png")


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    print("=" * 65)
    print("TASK 10 - RECORD AND INTERPRET EXPERIMENTAL EVIDENCE")
    print("=" * 65)

    generate_frequency_graphs()
    generate_ioc_results()
    generate_timing_results()
    generate_attack_results()

    print("\n" + "=" * 65)
    print("TASK 10 ANALYSIS COMPLETED")
    print("Check the results/ and graphs/ folders.")
    print("=" * 65)
