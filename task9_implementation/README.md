# Task 9 – Implementation and Testing

## 1. Objective

The objective of this task is to implement and test the selected cryptographic schemes, cryptanalysis techniques and steganography method using Python. The implementation verifies encryption and decryption correctness, evaluates the performance of different ciphers and demonstrates Least Significant Bit (LSB) steganography for hiding confidential patient information inside an image.

## 2. Tools and Technologies Used

- **Programming Language:** Python
- **Libraries:** Pillow (PIL) and standard Python libraries
- **Environment:** Windows 11, PowerShell
- **Cryptographic Schemes:** Caesar, Monoalphabetic Substitution, Vigenère, Columnar Transposition and Hill Cipher.
- **Steganography Technique:** Least Significant Bit (LSB)

## 3. Cryptographic Implementation

The program `cipher_tests.py` implements five encryption schemes:

1. Caesar Cipher
2. Monoalphabetic Substitution Cipher
3. Vigenère Cipher
4. Columnar Transposition Cipher
5. Hill Cipher using a modulo-36 alphabet consisting of uppercase letters and digits.

Encryption and decryption functions were implemented for each scheme. The program also includes frequency analysis and Caesar brute-force testing to demonstrate basic cryptanalysis techniques.

### 3.1 Correctness Testing

The correctness of each cipher was verified using round-trip testing. A cipher passes when decrypting the encrypted plaintext produces the original plaintext.

| Cipher | Result |
|---|---|
| Caesar | PASS |
| Monoalphabetic | PASS |
| Vigenère | PASS |
| Columnar Transposition | PASS |
| Hill Cipher | PASS |

The Hill Cipher was additionally tested using patient-related identifiers and different input lengths:

- `PT20481AMOX500MG`
- `PATIENTRECORD`
- `A`
- `ABC`
- `ABCD`
- `PT-20481, AMOX 500MG!`

All test cases successfully recovered the original alphanumeric content. The Hill Cipher uses the modulo-36 alphabet, so spaces and punctuation are removed during its processing.

## 4. Performance Testing

All five encryption schemes were tested using identical plaintexts of 100, 1,000, 10,000 and 100,000 characters.

| Plaintext Size | Caesar (s) | Monoalphabetic (s) | Vigenère (s) | Columnar (s) | Hill (s) |
|---:|---:|---:|---:|---:|---:|
| 100 | 0.000085 | 0.000029 | 0.000133 | 0.000072 | 0.000386 |
| 1,000 | 0.000494 | 0.000040 | 0.001483 | 0.000269 | 0.003466 |
| 10,000 | 0.005161 | 0.000070 | 0.011137 | 0.001815 | 0.030733 |
| 100,000 | 0.043912 | 0.000477 | 0.083739 | 0.015299 | 0.229664 |

All five schemes successfully passed the round-trip tests for every plaintext size.

The results show that execution time generally increases with plaintext length. In this implementation, the monoalphabetic substitution cipher had the lowest measured execution time, while the Hill Cipher had the highest.

## 5. Cryptanalysis Demonstration

Basic cryptanalysis techniques were included in the cipher implementation.

### 5.1 Frequency Analysis

Frequency analysis was performed to identify the most frequently occurring characters in the ciphertext. The output showed the occurrence and relative frequency of individual letters.

### 5.2 Caesar Brute-Force Attack

The Caesar Cipher was tested using all possible shift candidates. The correct plaintext was recovered using shift key 3.

The recovered plaintext was:

`THE PATIENT RECORD PT20481 NEEDS SECURE TRANSFER`

This demonstrates the weakness of the Caesar Cipher because its limited key space makes exhaustive key searching practical.

## 6. LSB Steganography Implementation

A separate program named `steganography.py` was developed using the Pillow library.

The program hides a text message inside an RGB image by modifying the least significant bit of pixel colour values. A 32-bit message-length header is stored before the message to allow the extraction process to identify the message boundaries.

The implementation includes:

- Embedding a text message inside an image.
- Extracting the hidden message.
- Checking whether the image has sufficient capacity.
- Calculating Peak Signal-to-Noise Ratio (PSNR) to evaluate image distortion.

A sample 512 × 512 RGB image was created for testing.

### 6.1 Steganography Test Results

The following message was embedded:

`Confidential patient record PT20481`

The extracted message was identical to the original message.

| Test | Result |
|---|---|
| Message embedding | PASS |
| Message extraction | PASS |
| Original and extracted message comparison | PASS |
| PSNR calculation | 86.0837 dB |
| Oversized message handling | PASS |

The high PSNR value indicates that the changes introduced during message embedding were very small and the resulting image remained visually similar to the original.

### 6.2 Capacity and Error Handling

The implementation checks whether the message can fit inside the selected image before embedding it.

An oversized message containing 100,000 characters was tested. Since it exceeded the available image capacity, the program correctly raised a `ValueError` with the message:

`Message is too large for this image.`

### 6.3 JPEG Compression Test

The stego image was converted into JPEG format and extraction was attempted again.

The extraction did not produce the original hidden message. This demonstrates that LSB steganography is sensitive to lossy image compression because JPEG compression can modify pixel values and destroy embedded bits.

Therefore, lossless PNG format is preferred for preserving the hidden message.

## 7. Reproducibility

The following steps can be used to reproduce the implementation and tests.

**Step 1:** Install the required Pillow library.

```powershell
pip install Pillow