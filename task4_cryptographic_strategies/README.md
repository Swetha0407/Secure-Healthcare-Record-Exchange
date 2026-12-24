# Task 4 – Design the Cryptographic Strategies

**Assignment:** Secure Patient-Record Exchange Strategy for a Multi-Hospital Healthcare Network  
**Marks:** 4

## 1. Introduction

The healthcare network consists of one central hospital and 25 satellite clinics that exchange confidential patient information over a public network.

To understand how different classical encryption techniques protect transmitted information, three distinct cryptographic schemes are implemented and compared:

1. Caesar Cipher – Monoalphabetic substitution cipher.
2. Vigenère Cipher – Polyalphabetic substitution cipher.
3. Columnar Transposition Cipher – Transposition cipher.

Each technique uses a different encryption approach and demonstrates how plaintext can be transformed into ciphertext and recovered through decryption.

## 2. Common Healthcare Message

The following message is used to demonstrate all three encryption techniques:

**Plaintext:**

`PATIENTRECORDSNEEDSECURETRANSFER`

This message represents the secure transfer of patient records between a satellite clinic and the central hospital.

The same message is used in all three implementations to make the encrypted outputs easier to compare.

---

## 3. Caesar Cipher

### 3.1 Introduction

The Caesar cipher is a substitution encryption technique in which every letter in the plaintext is shifted by a fixed number of positions in the alphabet.

It is one of the simplest classical encryption techniques.

### 3.2 Key Definition

The encryption key is the number of positions by which each letter is shifted.

**Key (k) = 3**

The alphabet is treated as a circular sequence, meaning that shifting beyond Z continues again from A.

### 3.3 Encryption Formula

Each plaintext character is converted into a numerical value between 0 and 25.

The encryption formula is:

\[
C=(P+k)\bmod 26
\]

Where:

- P = Numerical value of plaintext character.
- k = Encryption key.
- C = Numerical value of ciphertext character.

### 3.4 Decryption Formula

\[
P=(C-k)\bmod 26
\]

The original character is recovered by shifting the ciphertext backwards using the same key.

### 3.5 Pseudocode

**Encryption:**

```text
BEGIN
    INPUT plaintext
    SET key = 3
    SET ciphertext = ""

    FOR each character in plaintext
        IF character is an alphabet
            CONVERT character into number
            SHIFT number by key
            APPLY modulo 26
            CONVERT result into character
            APPEND character to ciphertext
        ELSE
            APPEND original character
        END IF
    END FOR

    DISPLAY ciphertext
END
```

**Decryption:**

```text
BEGIN
    INPUT ciphertext
    SET key = 3
    SET plaintext = ""

    FOR each character in ciphertext
        SHIFT character backwards by key
        APPLY modulo 26
        CONVERT result into character
        APPEND character to plaintext
    END FOR

    DISPLAY plaintext
END
```

### 3.6 Worked Example

Original message:

`PATIENTRECORDSNEEDSECURETRANSFER`

Encryption key:

`3`

Example character encryption:

- P = 15
- C = (15 + 3) mod 26
- C = 18
- 18 represents S.

The same operation is performed on every character.

**Encrypted message:**

`SDWLHQWUHFRUGVQHHGVHFXUHWUDQVIHU`

**Decrypted message:**

`PATIENTRECORDSNEEDSECURETRANSFER`

### 3.7 Justification for Selection

The Caesar cipher is selected because it demonstrates the basic principle of substitution encryption using a fixed key. It is simple to implement and provides a foundation for understanding more advanced substitution techniques.

However, its small key space makes it highly vulnerable to brute-force attacks and frequency analysis. Therefore, it is suitable for educational comparison but not for protecting real healthcare information.

---

## 4. Vigenère Cipher

### 4.1 Introduction

The Vigenère cipher is a polyalphabetic substitution technique that uses a repeating keyword to encrypt plaintext.

Unlike the Caesar cipher, which applies the same shift to every character, the Vigenère cipher applies different shifts based on the corresponding keyword characters.

### 4.2 Key Definition

The encryption key is a keyword repeated until it matches the length of the plaintext.

**Key = HEALTH**

The key characters determine the individual shifts applied to the plaintext.

For example:

- H represents shift 7.
- E represents shift 4.
- A represents shift 0.
- L represents shift 11.

### 4.3 Encryption Formula

\[
C_i=(P_i+K_i)\bmod 26
\]

Where:

- \(P_i\) = Numerical value of plaintext character.
- \(K_i\) = Numerical value of the corresponding key character.
- \(C_i\) = Numerical value of ciphertext character.

### 4.4 Decryption Formula

\[
P_i=(C_i-K_i)\bmod 26
\]

The same repeating key is used to reverse the encryption process.

### 4.5 Pseudocode

**Encryption:**

```text
BEGIN
    INPUT plaintext
    SET key = "HEALTH"
    SET ciphertext = ""
    SET key_index = 0

    FOR each character in plaintext
        IF character is an alphabet
            FIND corresponding key character
            CONVERT key character into numerical shift
            ADD shift to plaintext character
            APPLY modulo 26
            CONVERT result into character
            APPEND to ciphertext
            INCREMENT key_index
        ELSE
            APPEND original character
        END IF
    END FOR

    DISPLAY ciphertext
END
```

**Decryption:**

```text
BEGIN
    INPUT ciphertext
    SET key = "HEALTH"
    SET plaintext = ""
    SET key_index = 0

    FOR each character in ciphertext
        FIND corresponding key character
        CONVERT key character into numerical shift
        SUBTRACT shift from ciphertext character
        APPLY modulo 26
        CONVERT result into character
        APPEND to plaintext
        INCREMENT key_index
    END FOR

    DISPLAY plaintext
END
```

### 4.6 Worked Example

Original message:

`PATIENTRECORDSNEEDSECURETRANSFER`

Encryption key:

`HEALTH`

The key is repeated to match the message length.

Example character encryption:

- Plaintext P = 15.
- Key H = 7.
- C = (15 + 7) mod 26.
- C = 22.
- 22 represents W.

The operation is repeated using the corresponding key character for every plaintext character.

**Encrypted message:**

`WETIXUAVENHYKWNPXKZICFKLAVAYLMLV`

**Decrypted message:**

`PATIENTRECORDSNEEDSECURETRANSFER`

### 4.7 Justification for Selection

The Vigenère cipher is selected because it demonstrates polyalphabetic substitution, which is more complex than a fixed-shift substitution cipher.

Using a repeating keyword creates different shifts for different characters, making simple frequency analysis more difficult than with the Caesar cipher.

However, repeated-key patterns can still be exploited through cryptanalysis. Therefore, it is useful for comparing substitution techniques but is not suitable for modern healthcare data protection.

---

## 5. Columnar Transposition Cipher

### 5.1 Introduction

The Columnar Transposition cipher is a classical transposition technique that encrypts information by rearranging the positions of characters according to a keyword.

Unlike substitution ciphers, it does not replace the original letters. It changes their order.

### 5.2 Key Definition

The encryption key is a keyword that determines the order in which columns are read.

**Key = HOSPITAL**

The letters of the keyword are arranged alphabetically to determine the column-reading sequence. If letters repeat, their original positions are used to maintain a consistent order.

### 5.3 Encryption Algorithm

The plaintext is written row by row into a grid containing as many columns as there are characters in the key.

The columns are then read in alphabetical order of their corresponding key characters.

### 5.4 Decryption Algorithm

During decryption, the ciphertext is divided into columns according to the original key order and their calculated lengths.

The columns are then rearranged into their original positions and read row by row to recover the plaintext.

### 5.5 Pseudocode

**Encryption:**

```text
BEGIN
    INPUT plaintext
    INPUT key
    REMOVE spaces from plaintext
    SET columns = length of key

    ARRANGE plaintext into rows
    USING the number of columns in the key

    SORT column positions alphabetically by key

    SET ciphertext = ""

    FOR each column in sorted order
        READ characters from top to bottom
        APPEND characters to ciphertext
    END FOR

    DISPLAY ciphertext
END
```

**Decryption:**

```text
BEGIN
    INPUT ciphertext
    INPUT key

    CALCULATE number of columns
    CALCULATE number of rows
    DETERMINE original column lengths

    SORT column positions alphabetically by key

    DIVIDE ciphertext into columns
    ACCORDING TO the calculated lengths

    RESTORE columns to original positions

    READ characters row by row

    DISPLAY plaintext
END
```

### 5.6 Worked Example

Original message:

`PATIENTRECORDSNEEDSECURETRANSFER`

Encryption key:

`HOSPITAL`

The plaintext is arranged into eight columns according to the length of the key.

The columns are then read in alphabetical order of the keyword characters.

Alphabetical key order:

`A, H, I, L, O, P, S, T`

The characters collected from these columns form the ciphertext.

**Encrypted message:**

`TNREPEETDECSEREACDRIRENTOSANSUF`

**Decrypted message:**

`PATIENTRECORDSNEEDSECURETRANSFER`

The final row is incomplete, so only the available characters are included. No padding characters are required.

### 5.7 Justification for Selection

The Columnar Transposition cipher is selected because it demonstrates a fundamentally different encryption approach compared with substitution ciphers.

It preserves the original characters but changes their positions, making it useful for understanding transposition-based encryption.

It also provides a meaningful comparison with Caesar and Vigenère ciphers because it relies on rearrangement rather than character substitution.

However, character frequencies remain unchanged, and the technique is vulnerable to cryptanalysis. It is therefore suitable for educational purposes rather than real healthcare security.

---

## 6. Comparison of the Three Cryptographic Schemes

| Feature | Caesar Cipher | Vigenère Cipher | Columnar Transposition |
|---|---|---|---|
| Encryption Type | Substitution | Polyalphabetic Substitution | Transposition |
| Key | Numeric shift | Repeating keyword | Columnar keyword |
| Main Operation | Shifts letters | Applies varying shifts | Rearranges letters |
| Character Replacement | Yes | Yes | No |
| Character Order Changed | No | No | Yes |
| Decryption Key | Same numeric key | Same keyword | Same keyword |
| Relative Complexity | Low | Medium | Medium |

## 7. Implementation Summary

All three algorithms were implemented using Python.

Each program performs the following operations:

1. Accepts or defines a healthcare-related plaintext message.
2. Uses the selected encryption key.
3. Converts the plaintext into ciphertext.
4. Decrypts the ciphertext using the corresponding key.
5. Displays the original, encrypted and decrypted messages.

### Execution Commands

**Caesar Cipher**

```bash
python caesar.py
```

**Vigenère Cipher**

```bash
python vigenere.py
```

**Columnar Transposition Cipher**

```bash
python columnar_transposition.py
```

### Execution Results

All three programs successfully encrypted the healthcare message and recovered the original plaintext through decryption.

| Cipher | Key | Decryption Result |
|---|---|---|
| Caesar | 3 | Successful |
| Vigenère | HEALTH | Successful |
| Columnar Transposition | HOSPITAL | Successful |

### Evidence

The execution screenshots are maintained in the project's `evidence` directory:

- `task4_caesar_output.png`
- `task4_vigenere_output.png`
- `task4_columnar_transposition_output.png`

## 8. Conclusion

Three distinct classical encryption techniques were implemented and evaluated using a common healthcare-related message.

The Caesar cipher demonstrated fixed-shift substitution, the Vigenère cipher demonstrated polyalphabetic substitution using a repeating keyword, and the Columnar Transposition cipher demonstrated character rearrangement.

All three implementations successfully performed encryption and decryption, recovering the original message.

The comparison highlights how different classical encryption techniques transform information using different algorithms and keys. However, their limitations against modern cryptanalytic techniques mean they should not be relied upon to protect actual patient records.

This exercise provides a foundation for understanding encryption mechanisms and comparing their mathematical properties in the next task.