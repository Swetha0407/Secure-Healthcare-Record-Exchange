# Task 8 – Evaluation of Steganography

## 1. Introduction

Steganography is a technique used to hide secret information inside an ordinary file, such as an image, audio file or video, so that the existence of the information is not easily noticed. In a healthcare network, it can be considered as a method of carrying supplementary information alongside a medical image.

For this task, Least Significant Bit (LSB) image steganography is selected to demonstrate how a short patient-related report can be hidden inside a medical scan image.

## 2. Proposed Steganography Method – LSB Embedding

The Least Significant Bit (LSB) technique hides information by modifying the least significant bit of selected image pixel values. Since only the last bit is changed, the visual difference between the original and modified image is generally very small.

### 2.1 Embedding Process

1. Select a medical scan image and create a separate working copy.
2. Convert the short report into binary form.
3. Read the pixel values of the working image.
4. Replace the least significant bit of selected pixel values with the corresponding bits of the report.
5. Save the modified image in a lossless format such as PNG.

For example, consider a pixel value of 150:

- Original binary value: `10010110`
- Modified binary value: `10010111`
- Original decimal value: 150
- Modified decimal value: 151

Only the least significant bit is changed, resulting in a difference of one intensity level.

### 2.2 Extraction Process

The receiver reads the least significant bits from the selected pixels in the same order and groups them into bytes. These bytes are converted back into characters to reconstruct the hidden report.

A message-length header or an agreed termination marker can be used to identify where the hidden report ends.

## 3. Storage Capacity

The theoretical storage capacity depends on the dimensions and colour format of the image.

For a grayscale image using one LSB per pixel:

**Capacity = (Width × Height) / 8 bytes**

For example, consider a 512 × 512 grayscale medical image:

- Total pixels = 512 × 512 = 262,144
- One bit is stored per pixel.
- Total capacity = 262,144 / 8
- **Theoretical capacity = 32,768 bytes (32 KB)**

For an RGB image, one LSB can be used in each of the three colour channels, giving a theoretical capacity of three times that of a grayscale image of the same dimensions.

The actual usable capacity will be lower after accounting for message headers and other metadata.

## 4. Comparison Between Steganography and Encryption

| Evaluation Criterion | Steganography | Encryption |
|---|---|---|
| Capacity | Depends on the size and format of the carrier image. | Depends on the encryption scheme and message size. |
| Imperceptibility | Attempts to hide the existence of the message. | Does not hide the existence of the encrypted message. |
| Robustness | Hidden data may be lost through compression, resizing or image processing. | Proper encryption protects the message even if the ciphertext is intercepted. |
| Detectability | May be detected through statistical analysis of image pixels. | Encrypted data is visibly transformed but does not reveal its plaintext without the key. |

Steganography focuses on hiding the presence of information, whereas encryption focuses on protecting the information from being understood by unauthorised parties.

## 5. Risks in Medical Imaging

Although LSB embedding produces only small pixel-value changes, modifying medical images requires special care.

- **Diagnostic accuracy:** Even small changes to pixel values may be undesirable in medical images, particularly when doctors examine subtle differences in intensity.
- **Image processing:** Compression, resizing, filtering or format conversion may destroy the hidden information.
- **Data integrity:** The modified image may no longer be identical to the original diagnostic image.
- **Reliability:** The receiver may not be able to extract the hidden report if the image is altered during transmission or storage.

To reduce these risks, the original medical image must never be modified. Steganography should be performed only on a separate copy, while the original image is retained for diagnosis and clinical reference.

## 6. Security Improvement – Encrypt Then Embed

Steganography alone does not provide sufficient confidentiality because the hidden report may be extracted if the embedding technique is discovered.

A stronger approach is to encrypt the report before embedding it into the image.

The process is:

1. Prepare the patient-related report.
2. Encrypt the report using a secure encryption algorithm.
3. Convert the resulting ciphertext into binary form.
4. Embed the ciphertext into a separate copy of the medical image using LSB.
5. Transmit the modified image to the intended receiver.
6. Extract the hidden ciphertext and decrypt it using the appropriate key.

This approach provides two layers of protection. Steganography attempts to conceal the presence of the information, while encryption protects its contents if it is discovered.

For a real healthcare system, a modern authenticated encryption scheme such as AES-GCM would be more appropriate than relying on classical substitution or transposition ciphers.

## 7. Conclusion

LSB steganography provides a simple way to hide supplementary information inside an image with minimal visible changes. However, its reliability and suitability are limited in healthcare environments because image processing can destroy the hidden data, and even small pixel modifications may be undesirable in diagnostic records. Therefore, the original medical image should always be preserved, and steganography should only be considered for separate, non-diagnostic copies. It must not be treated as a replacement for encryption. Combining encryption with steganography offers better protection by concealing the presence of information while also protecting its contents from unauthorised access.