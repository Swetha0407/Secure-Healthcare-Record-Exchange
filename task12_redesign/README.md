# Task 12 – Re-evaluate and Adapt the Design

## Objective

Re-evaluate the original healthcare security design under the new threat scenario involving an insider who has collected hundreds of ciphertexts encrypted using the same key. The task also considers the requirement to hide confidential reports inside medical scan images.

## Scenario

The healthcare network consists of one central hospital and 25 satellite clinics. An insider at one clinic has been collecting encrypted messages containing predictable headers such as `PATIENT ID`, `DIAGNOSIS:` and `PRESCRIPTION:`.

This creates additional risks related to:

- Repeated-key cryptanalysis.
- Known-plaintext attacks.
- Insider misuse of authorized access.
- Exposure of predictable message structures.
- Detection or destruction of hidden information in medical images.

## Work Completed

### A. Impact Analysis
- Compared the original external-attacker threat model with the new insider threat.
- Identified weaknesses in the assumptions of key secrecy, key reuse and predictable message formats.
- Explained how large ciphertext collections increase the risk of cryptanalysis.

### B. Evaluation of the Original Design
- Evaluated Caesar, Monoalphabetic, Vigenère, Columnar Transposition and Hill ciphers against the new attacker capabilities.
- Used keyspace calculations and previous cryptanalysis results to support the evaluation.
- Examined the usefulness and limitations of Bell-LaPadula against an authorized insider.

### C. Adaptation and Redesign
- Recommended separate cryptographic credentials for individual clinics.
- Proposed session-based keys, periodic key rotation and immediate key revocation.
- Recommended reducing predictable message structures.
- Proposed an encrypt-then-embed approach for hiding reports inside medical scan images using LSB steganography.

### D. Evidence-Based Defence
- Connected the revised design to the mathematical analysis from Task 5.
- Used cryptanalysis observations from Task 6.
- Referenced the steganography implementation and PSNR results from Task 9.
- Evaluated usability and key-management requirements across 25 clinics.
- Explained why classical encryption cannot independently guarantee all healthcare security goals.

## Recommended Security Architecture

The revised design combines:

1. User authentication.
2. Bell-LaPadula access control.
3. Separate clinic credentials.
4. Session-based key management and key rotation.
5. AES-GCM authenticated encryption.
6. Encrypt-then-embed LSB steganography.
7. Monitoring and auditing.
8. Secure storage and recovery.

## Evidence and References

This task reuses experimental evidence from the earlier tasks:

| Previous Task | Evidence Used |
|---|---|
| Task 5 | Keyspace calculations and Hill cipher mathematical analysis. |
| Task 6 | Caesar brute-force, Vigenère Kasiski/IOC and transposition cryptanalysis. |
| Task 8 | LSB steganography concepts and evaluation. |
| Task 9 | Cipher testing and steganography implementation, including extraction and PSNR. |
| Task 10 | Experimental comparisons and execution-time analysis. |
| Task 11 | Original final security architecture and Bell-LaPadula recommendation. |

## Conclusion

The original security design was modified to address the increased risks caused by insider access, repeated-key usage and predictable message formats. The revised approach combines stronger key management, authenticated encryption, access control, monitoring and controlled steganography.

No separate implementation was required for this task because the evaluation and redesign were supported using mathematical calculations and experimental evidence from the previous tasks.