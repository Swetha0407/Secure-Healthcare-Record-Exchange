# Task 5 – Mathematical Analysis of the Cryptographic Schemes

## 1. Introduction

This task analyses the mathematical properties of five classical encryption schemes: Caesar Cipher, Monoalphabetic Substitution Cipher, Vigenère Cipher, Hill Cipher and Columnar Transposition Cipher.

The analysis focuses on their key-space sizes, encryption functions, mathematical conditions and resistance to attacks. It also examines whether a large key space alone is sufficient to guarantee cryptographic security.

For all alphabet-based calculations, letters are represented numerically as:

A = 0, B = 1, C = 2, ..., Z = 25.

All arithmetic involving alphabet values is performed modulo 26.

---

## 2. Key-Space Analysis

Key space refers to the total number of distinct keys that can be used by an encryption algorithm.

### 2.1 Caesar Cipher

The Caesar cipher uses a fixed shift value as its encryption key.

The possible meaningful shifts are from 1 to 25.

Therefore,

Key Space = 25

The encryption and decryption functions are:

**Encryption:**

C = (P + k) mod 26

**Decryption:**

P = (C - k) mod 26

Where:
- P represents the plaintext letter.
- C represents the ciphertext letter.
- k represents the shift key.

Since there are only 25 meaningful keys, an attacker can easily test every possible shift using a brute-force attack.

### 2.2 Monoalphabetic Substitution Cipher

The monoalphabetic substitution cipher replaces each alphabet letter with a unique letter.

The first letter has 26 possible replacements, the second has 25 remaining choices, and this continues until the last letter has one remaining choice.

Therefore,

Key Space = 26 × 25 × 24 × ... × 1

Key Space = 26!

Key Space ≈ 4.03 × 10²⁶

This gives an extremely large number of possible substitution keys.

The encryption function can be represented as:

C = σ(P)

Where σ represents a permutation of the 26 alphabet symbols.

The decryption function is:

P = σ⁻¹(C)

Despite its large key space, the cipher has weaknesses because it preserves letter-frequency patterns.

### 2.3 Vigenère Cipher

The Vigenère cipher uses a repeating keyword to encrypt plaintext characters.

If the keyword contains m characters, each character can have 26 possible values.

Therefore,

Key Space = 26 × 26 × ... × 26

Key Space = 26ᵐ

For our implementation, the keyword is HEALTH, which contains six characters.

Key Space = 26⁶

Key Space = 308,915,776

The encryption function is:

Cᵢ = (Pᵢ + Kᵢ) mod 26

The decryption function is:

Pᵢ = (Cᵢ - Kᵢ) mod 26

Where Kᵢ represents the repeating keyword character at position i.

### 2.4 Hill Cipher

The Hill cipher uses an invertible square matrix as its encryption key.

For an n × n matrix, the total number of possible matrices is 26ⁿ². However, only matrices having an inverse modulo 26 are valid encryption keys.

The key-space size is:

K = |GL(n, Z₂₆)|

Using the Chinese Remainder Theorem:

K = |GL(n, F₂)| × |GL(n, F₁₃)|

The general formula is:

K = ∏ (pⁿ - pⁱ), for p ∈ {2, 13} and i = 0 to n - 1.

For a 2 × 2 Hill cipher:

|GL(2, F₂)| = (2² - 1)(2² - 2)

= 3 × 2 = 6

|GL(2, F₁₃)| = (13² - 1)(13² - 13)

= 168 × 156 = 26,208

Therefore,

Key Space = 6 × 26,208

**Key Space = 157,248**

The encryption function is:

C = KP mod 26

The decryption function is:

P = K⁻¹C mod 26

Here, K must be an invertible matrix modulo 26.

### 2.5 Columnar Transposition Cipher

The columnar transposition cipher rearranges plaintext characters according to the order of columns defined by a keyword.

If the key contains n distinct column positions, the number of possible column arrangements is:

Key Space = n!

For our implementation, the keyword is HOSPITAL, containing eight distinct characters.

Key Space = 8!

Key Space = 8 × 7 × 6 × 5 × 4 × 3 × 2 × 1

**Key Space = 40,320**

The encryption can be represented as a permutation of plaintext positions:

Cⱼ = Pπ(j)

Where π represents the column-reading permutation determined by the key.

The decryption applies the inverse permutation:

Pᵢ = Cπ⁻¹(i)

Unlike substitution ciphers, transposition changes the positions of characters rather than their alphabet values.

---

## 3. Hill Cipher – Invertibility Condition

The Hill cipher requires an inverse matrix for decryption.

The inverse of a key matrix K modulo 26 exists only when:

**gcd(det(K), 26) = 1**

This means the determinant and 26 must be coprime.

Consider the matrix:

K = [[3, 3], [2, 5]]

The determinant is:

det(K) = (3 × 5) - (3 × 2)

det(K) = 15 - 6 = 9

Now,

gcd(9, 26) = 1

Therefore, the matrix is invertible modulo 26 and can be used as a valid Hill cipher key.

If the determinant and 26 have a common factor greater than 1, the matrix does not have an inverse modulo 26 and cannot be used as a valid Hill cipher key.

---

## 4. Hill Cipher – Matrix Inverse Calculation by Hand

Given:

K = [[3, 3], [2, 5]]

**Step 1: Calculate the determinant**

det(K) = (3 × 5) - (3 × 2)

det(K) = 9

**Step 2: Find the modular inverse of the determinant**

We need a value x such that:

9x ≡ 1 (mod 26)

Taking x = 3:

9 × 3 = 27

27 mod 26 = 1

Therefore,

9⁻¹ = 3 (mod 26)

**Step 3: Calculate the adjugate matrix**

For a 2 × 2 matrix:

K = [[a, b], [c, d]]

The adjugate is:

adj(K) = [[d, -b], [-c, a]]

Therefore,

adj(K) = [[5, -3], [-2, 3]]

**Step 4: Calculate the inverse**

K⁻¹ = det(K)⁻¹ × adj(K) mod 26

K⁻¹ = 3 × [[5, -3], [-2, 3]] mod 26

K⁻¹ = [[15, -9], [-6, 9]] mod 26

**Step 5: Convert negative values into positive modulo 26 values**

- -9 mod 26 = 17
- -6 mod 26 = 20

Therefore, the final inverse is:

**K⁻¹ = [[15, 17], [20, 9]] mod 26**

### Verification

To verify the inverse:

KK⁻¹ = I mod 26

[[3, 3], [2, 5]] × [[15, 17], [20, 9]]

= [[105, 78], [130, 79]]

Taking modulo 26:

= [[1, 0], [0, 1]]

This is the identity matrix.

Therefore, the calculated inverse is correct.

---

## 5. Encryption Functions – Summary

The mathematical encryption functions of the five schemes are summarised below.

| Cipher | Encryption function |
|---|---|
| Caesar | C = (P + k) mod 26 |
| Monoalphabetic | C = σ(P) |
| Vigenère | Cᵢ = (Pᵢ + Kᵢ) mod 26 |
| Hill | C = KP mod 26 |
| Columnar Transposition | Cⱼ = Pπ(j) |

These functions demonstrate the different mathematical approaches used by the encryption schemes.

Caesar and Vigenère perform modular addition, monoalphabetic substitution uses a letter permutation, Hill uses matrix multiplication, and columnar transposition rearranges character positions.

---

## 6. Does a Large Key Space Guarantee Strong Security?

A large key space does not necessarily guarantee strong cryptographic security.

The monoalphabetic substitution cipher is a suitable example.

Its key space is 26!, approximately 4.03 × 10²⁶ possible keys. This makes a brute-force attack difficult because an attacker would need to consider an enormous number of possible substitutions.

However, the cipher preserves the frequency patterns of the original language.

For example:
- Frequently occurring letters remain frequently occurring after encryption.
- Repeated letters in the plaintext remain repeated in the ciphertext.
- Word patterns and character repetition are preserved.

An attacker can use frequency analysis to identify commonly occurring ciphertext letters and compare them with the expected frequency of letters in English.

This can help recover the plaintext without testing every possible key.

Therefore, even though the monoalphabetic cipher has a large key space, its structural weakness makes it vulnerable to cryptanalysis.

**Conclusion:** Cryptographic strength depends not only on the size of the key space but also on the mathematical structure of the algorithm and its resistance to attacks.

---

## 7. Conclusion

This mathematical analysis compared five classical encryption schemes based on their key-space sizes and encryption functions.

The Caesar cipher has a very small key space, while monoalphabetic substitution has a significantly larger number of possible keys. Vigenère uses a keyword-based key space, Hill cipher depends on invertible matrices, and columnar transposition depends on column permutations.

The Hill cipher analysis demonstrated the importance of the determinant condition for modular matrix inversion and showed how to calculate and verify an inverse manually.

Finally, the monoalphabetic substitution example demonstrated that a large key space alone does not guarantee strong security. The structure of an encryption algorithm and its resistance to cryptanalysis are equally important considerations.