
import os
import csv
import time
import math
import random
import string
from collections import Counter

import matplotlib.pyplot as plt

# --------------------------------------------------
# TASK 10: EXPERIMENTAL ANALYSIS
# --------------------------------------------------

OUTPUT_DIR = "../results"
os.makedirs(OUTPUT_DIR, exist_ok=True)

ALPHABET = string.ascii_uppercase

PLAINTEXT = (
    "THE PATIENT RECORD MUST BE PROTECTED DURING "
    "SECURE COMMUNICATION BETWEEN THE HOSPITAL AND "
    "SATELLITE CLINICS. MEDICAL REPORTS AND PRESCRIPTIONS "
    "CONTAIN CONFIDENTIAL INFORMATION THAT MUST REMAIN "
    "SAFE FROM UNAUTHORIZED ACCESS AND MODIFICATION."
)

SUB_KEY = "QWERTYUIOPASDFGHJKLZXCVBNM"
VIG_KEY = "HEALTH"
COL_KEY = "HOSPITAL"

SIZES = [100, 1000, 10000, 100000]


# --------------------------------------------------
# TEXT PROCESSING
# --------------------------------------------------

def clean(text):
    return "".join(c for c in text.upper() if c.isalpha())


def make_text(size):
    base = clean(PLAINTEXT)
    return (base * (size // len(base) + 1))[:size]


# --------------------------------------------------
# CIPHER IMPLEMENTATIONS
# --------------------------------------------------

def caesar_encrypt(text, key=3):
    return "".join(
        chr((ord(c) - 65 + key) % 26 + 65)
        for c in clean(text)
    )


def caesar_decrypt(text, key=3):
    return "".join(
        chr((ord(c) - 65 - key) % 26 + 65)
        for c in text
    )


def mono_encrypt(text):
    mapping = dict(zip(ALPHABET, SUB_KEY))
    return "".join(mapping[c] for c in clean(text))


def mono_decrypt(text):
    mapping = dict(zip(SUB_KEY, ALPHABET))
    return "".join(mapping[c] for c in text)


def vigenere_encrypt(text):
    text = clean(text)
    result = ""

    for i, char in enumerate(text):
        shift = ord(VIG_KEY[i % len(VIG_KEY)]) - 65
        result += chr((ord(char) - 65 + shift) % 26 + 65)

    return result


def vigenere_decrypt(text):
    result = ""

    for i, char in enumerate(text):
        shift = ord(VIG_KEY[i % len(VIG_KEY)]) - 65
        result += chr((ord(char) - 65 - shift) % 26 + 65)

    return result


def columnar_encrypt(text):
    text = clean(text)
    cols = len(COL_KEY)

    padding = (-len(text)) % cols
    text += "X" * padding

    rows = len(text) // cols

    grid = [
        text[i:i + cols]
        for i in range(0, len(text), cols)
    ]

    order = sorted(range(cols), key=lambda i: COL_KEY[i])

    return "".join(
        grid[row][col]
        for col in order
        for row in range(rows)
    )


def columnar_decrypt(text):
    cols = len(COL_KEY)
    rows = len(text) // cols

    grid = [[""] * cols for _ in range(rows)]
    order = sorted(range(cols), key=lambda i: COL_KEY[i])

    index = 0

    for col in order:
        for row in range(rows):
            grid[row][col] = text[index]
            index += 1

    return "".join("".join(row) for row in grid).rstrip("X")


# Hill cipher over A-Z, modulo 26
HILL_KEY = [
    [3, 3],
    [2, 5]
]


def hill_encrypt(text):
    text = clean(text)

    if len(text) % 2:
        text += "X"

    result = ""

    for i in range(0, len(text), 2):
        a = ord(text[i]) - 65
        b = ord(text[i + 1]) - 65

        x = (3 * a + 3 * b) % 26
        y = (2 * a + 5 * b) % 26

        result += chr(x + 65) + chr(y + 65)

    return result


def hill_decrypt(text):
    # Inverse matrix modulo 26:
    # [[15, 17], [20, 9]]
    result = ""

    for i in range(0, len(text), 2):
        a = ord(text[i]) - 65
        b = ord(text[i + 1]) - 65

        x = (15 * a + 17 * b) % 26
        y = (20 * a + 9 * b) % 26

        result += chr(x + 65) + chr(y + 65)

    return result.rstrip("X")


CIPHERS = {
    "Caesar": (caesar_encrypt, caesar_decrypt),
    "Monoalphabetic": (mono_encrypt, mono_decrypt),
    "Vigenere": (vigenere_encrypt, vigenere_decrypt),
    "Columnar": (columnar_encrypt, columnar_decrypt),
    "Hill": (hill_encrypt, hill_decrypt)
}


# --------------------------------------------------
# LETTER FREQUENCY
# --------------------------------------------------

def frequency(text):
    counts = Counter(text)
    total = len(text)

    return {
        letter: counts[letter] / total * 100
        for letter in ALPHABET
    }


def save_frequency_results():
    plain = clean(PLAINTEXT)

    results = {
        "Plaintext": frequency(plain)
    }

    for name, (encrypt, decrypt) in CIPHERS.items():
        cipher = encrypt(plain)
        results[name] = frequency(cipher)

    with open(
        os.path.join(OUTPUT_DIR, "letter_frequency.csv"),
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)
        writer.writerow(["Letter"] + list(results.keys()))

        for letter in ALPHABET:
            writer.writerow(
                [letter] +
                [round(results[name][letter], 3)
                 for name in results]
            )

    plt.figure(figsize=(12, 6))

    for name, values in results.items():
        plt.plot(
            ALPHABET,
            [values[c] for c in ALPHABET],
            marker="o",
            label=name
        )

    plt.title("Letter Frequency Comparison")
    plt.xlabel("Letters")
    plt.ylabel("Frequency (%)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "letter_frequency.png"))
    plt.close()


# --------------------------------------------------
# INDEX OF COINCIDENCE
# --------------------------------------------------

def calculate_ioc(text):
    text = clean(text)
    n = len(text)

    if n < 2:
        return 0

    counts = Counter(text)

    numerator = sum(
        count * (count - 1)
        for count in counts.values()
    )

    return numerator / (n * (n - 1))


def save_ioc_results():
    plain = clean(PLAINTEXT)

    results = {
        "Plaintext": calculate_ioc(plain)
    }

    for name, (encrypt, decrypt) in CIPHERS.items():
        results[name] = calculate_ioc(encrypt(plain))

    with open(
        os.path.join(OUTPUT_DIR, "ioc_results.csv"),
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)
        writer.writerow(["Scheme", "IOC"])

        for name, value in results.items():
            writer.writerow([name, round(value, 5)])

    plt.figure(figsize=(10, 5))
    plt.bar(results.keys(), results.values())
    plt.title("Index of Coincidence Comparison")
    plt.xlabel("Encryption Scheme")
    plt.ylabel("Index of Coincidence")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "ioc_comparison.png"))
    plt.close()


# --------------------------------------------------
# ENCRYPTION AND DECRYPTION TIMING
# --------------------------------------------------

def measure_time(function, text):
    start = time.perf_counter()
    function(text)
    end = time.perf_counter()

    return end - start


def save_timing_results():
    encryption_results = []
    decryption_results = []

    for size in SIZES:
        text = make_text(size)

        for name, (encrypt, decrypt) in CIPHERS.items():

            ciphertext = encrypt(text)

            enc_time = measure_time(encrypt, text)
            dec_time = measure_time(decrypt, ciphertext)

            encryption_results.append(
                [size, name, enc_time]
            )

            decryption_results.append(
                [size, name, dec_time]
            )

    for filename, results in [
        ("encryption_time.csv", encryption_results),
        ("decryption_time.csv", decryption_results)
    ]:

        with open(
            os.path.join(OUTPUT_DIR, filename),
            "w",
            newline=""
        ) as file:

            writer = csv.writer(file)
            writer.writerow(
                ["Message Size", "Cipher", "Time (seconds)"]
            )
            writer.writerows(results)

    for filename, results, title in [
        ("encryption_time.png", encryption_results, "Encryption Time"),
        ("decryption_time.png", decryption_results, "Decryption Time")
    ]:

        plt.figure(figsize=(10, 6))

        for name in CIPHERS:
            x = [
                row[0] for row in results
                if row[1] == name
            ]

            y = [
                row[2] for row in results
                if row[1] == name
            ]

            plt.plot(x, y, marker="o", label=name)

        plt.title(title + " vs Message Size")
        plt.xlabel("Message Size (characters)")
        plt.ylabel("Time (seconds)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, filename))
        plt.close()


# --------------------------------------------------
# ATTACK SUCCESS EVIDENCE
# --------------------------------------------------

def save_attack_results():
    # These are qualitative outcomes from the earlier Task 6
    # attack experiments, not newly measured attack trials.
    results = [
        ["Caesar", 100, "Successful"],
        ["Caesar", 1000, "Successful"],
        ["Monoalphabetic", 100, "Partial"],
        ["Monoalphabetic", 1000, "Partial"],
        ["Vigenere", 100, "Key length identified"],
        ["Vigenere", 1000, "Key length identified"],
        ["Columnar", 100, "Successful"],
        ["Columnar", 1000, "Successful"],
        ["Hill", 100, "Known-plaintext demonstration"],
        ["Hill", 1000, "Known-plaintext demonstration"]
    ]

    with open(
        os.path.join(OUTPUT_DIR, "attack_success.csv"),
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)
        writer.writerow(
            ["Cipher", "Message Size", "Observed Task 6 Outcome"]
        )
        writer.writerows(results)

    labels = [
        "Caesar",
        "Monoalphabetic",
        "Vigenere",
        "Columnar",
        "Hill"
    ]

    # Plot qualitative outcome categories, not percentages.
    values = [3, 2, 2, 3, 1]

    plt.figure(figsize=(10, 5))
    plt.bar(labels, values)
    plt.title("Observed Cryptanalysis Outcomes from Task 6")
    plt.xlabel("Cipher")
    plt.ylabel("Outcome category (ordinal, not success rate)")
    plt.yticks([1, 2, 3], ["Demonstration", "Partial", "Successful"])
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "attack_success.png"))
    plt.close()


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():
    print("=" * 60)
    print("TASK 10: EXPERIMENTAL ANALYSIS")
    print("=" * 60)

    print("\nGenerating letter-frequency analysis...")
    save_frequency_results()

    print("Calculating Index of Coincidence...")
    save_ioc_results()

    print("Measuring encryption and decryption times...")
    save_timing_results()

    print("Recording observed cryptanalysis outcomes...")
    save_attack_results()

    print("\nAll CSV files and graphs generated successfully.")
    print("Output folder:", os.path.abspath(OUTPUT_DIR))

    print("\nGenerated files:")
    for filename in sorted(os.listdir(OUTPUT_DIR)):
        print("-", filename)


if __name__ == "__main__":
    main()
