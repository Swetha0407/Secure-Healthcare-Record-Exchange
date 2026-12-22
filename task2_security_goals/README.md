# Task 2 – Map and Judge Security Goals

**Assignment:** Evaluate, Design and Defend a Secure Patient-Record Exchange Strategy for a Multi-Hospital Healthcare Network  
**Course Outcome:** CO1 – Apply classical encryption techniques using symmetric and asymmetric ciphers to encrypt and decrypt data for ensuring data security  
**Marks:** 3

## 1. Introduction

The healthcare network connects one central hospital with 25 satellite clinics. It exchanges patient records, prescriptions, diagnostic reports, laboratory results and billing information over a public network. These activities require protection against unauthorized disclosure, modification, impersonation and service disruption.

This section maps five security goals—confidentiality, integrity, availability, authentication and non-repudiation—to three important system functions: record upload, prescription transmission and specialist consultation. It also evaluates the protection that classical ciphers can and cannot provide.

## 2. Security Goals

| Security goal | Meaning in the healthcare network |
|---|---|
| **Confidentiality** | Patient information must only be accessible to authorized personnel. |
| **Integrity** | Records, prescriptions and laboratory values must not be changed without authorization, and unauthorized changes must be detectable. |
| **Availability** | Authorized healthcare personnel must be able to access required records and services when needed. |
| **Authentication** | The identity of a user or message sender must be verified, such as confirming that a prescription came from the claimed specialist. |
| **Non-repudiation** | There should be reliable evidence of who performed or approved an action, so that the originator cannot credibly deny it later. |

## 3. Goal-to-Function Analysis

The importance of each goal differs according to the healthcare function. The ratings below indicate relative importance, not measured risk scores.

| System function | Confidentiality | Integrity | Availability | Authentication | Non-repudiation |
|---|---|---|---|---|---|
| **Record upload** | High | High | High | High | Medium |
| **Prescription transmission** | High | Critical | High | Critical | High |
| **Specialist consultation** | High | High | High | Critical | High |

### 3.1 Record Upload

When a satellite clinic uploads a patient's record to the central hospital:

- **Confidentiality – High:** Medical history, diagnoses and personal details must not be exposed to unauthorized users.
- **Integrity – High:** The uploaded record must remain accurate. Altered patient details or laboratory results could lead to incorrect decisions.
- **Availability – High:** The central hospital and authorized clinical staff must be able to retrieve the uploaded record when required.
- **Authentication – High:** The system must verify the identity of the clinic or staff member uploading the record.
- **Non-repudiation – Medium:** Evidence of the upload and its origin is useful for accountability and resolving disputes.

### 3.2 Prescription Transmission

When a specialist sends a prescription to a satellite clinic:

- **Confidentiality – High:** The patient's medical condition and treatment details must be protected.
- **Integrity – Critical:** The medicine name, dosage and instructions must not be altered. An incorrect dosage can directly harm a patient.
- **Availability – High:** The prescription must reach the clinic in time for treatment.
- **Authentication – Critical:** The receiving clinic must be able to verify that the prescription was issued by an authorized doctor.
- **Non-repudiation – High:** There should be evidence of the doctor who issued or approved the prescription.

### 3.3 Specialist Consultation

When a specialist communicates an opinion or treatment recommendation to a clinic:

- **Confidentiality – High:** The patient's condition and consultation details must remain private.
- **Integrity – High:** The specialist's observations and recommendations must not be modified.
- **Availability – High:** The consultation information must be accessible to the treating team when needed.
- **Authentication – Critical:** The clinic must verify the identity and authority of the specialist providing the opinion.
- **Non-repudiation – High:** The consultation and its recommendations should be traceable to the specialist who provided them.

## 4. What Classical Ciphers Can and Cannot Provide

Classical encryption techniques transform plaintext into ciphertext using an algorithm and a key. Their main security purpose is to make the message content difficult for an unauthorized person to understand.

| Classical technique | Main operation | Confidentiality assessment | Integrity, authentication and non-repudiation |
|---|---|---|---|
| **Caesar cipher** | Shifts each letter by a fixed number of positions. | Very weak; its small key space can be searched easily. | Does not provide these goals. |
| **Monoalphabetic substitution** | Replaces each plaintext letter with another letter according to a fixed substitution. | Weak; frequency analysis can reveal the substitution. | Does not provide these goals. |
| **Vigenère cipher** | Uses a repeating keyword to apply multiple alphabetic shifts. | Limited; repeated-key patterns and statistical analysis can weaken it. | Does not provide these goals. |
| **Hill cipher** | Uses matrix multiplication over modular arithmetic to transform blocks of letters. | Limited; known-plaintext attacks can recover the key under suitable conditions. | Does not provide these goals. |
| **Columnar transposition** | Rearranges the positions of characters according to a column key. | Limited; it changes character positions but preserves character frequencies. | Does not provide these goals. |

### 4.1 What They Can Provide

Classical ciphers can provide a basic form of **confidentiality** by concealing the readable contents of a message from someone who does not know the key. Their actual strength varies, and the classical methods listed above are not suitable for protecting real patient records against modern attackers.

### 4.2 What They Cannot Provide

Classical encryption by itself does not provide:

1. **Integrity:** It does not reliably detect whether a ciphertext or the resulting message has been modified.
2. **Authentication:** It does not prove who created or sent the message.
3. **Availability:** It cannot ensure that a network, server or communication link remains operational.
4. **Non-repudiation:** Shared-key encryption does not independently provide publicly verifiable proof that a particular person sent a message.

Encryption and access control also solve different problems. Encryption conceals message contents, while access control determines which users are permitted to read or write particular records.

## 5. Why Successful Decryption Does Not Prove Authenticity or Integrity

Consider a specialist doctor sending the following prescription to a satellite clinic:

`PATIENT ID: PT20481 | MEDICINE: AMOX | DOSAGE: 250MG`

The message is encrypted using a classical cipher and transmitted over the public network.

Suppose an attacker intercepts and modifies the ciphertext before forwarding it to the clinic. The receiving system may still process and decrypt the modified ciphertext. Depending on the cipher and the modification, the result may be altered plaintext or an invalid-looking message.

Even if the received message decrypts into readable text, **successful decryption alone does not prove that the message came from the claimed doctor or that its contents remained unchanged**.

- **Authenticity is not established:** The cipher does not identify the sender. Anyone who obtains or guesses the key may be able to create ciphertext that decrypts successfully.
- **Integrity is not established:** Classical encryption does not inherently provide a tamper-detection mechanism. A readable decrypted result is not proof that the original message was preserved.

For example, if the dosage in a prescription is changed, the receiving clinic needs a separate way to detect that the message has been altered and to verify that it was issued by the authorized specialist. Decryption alone cannot provide either assurance.

## 6. Security Gaps Left by Classical Techniques

| Security requirement | Gap in classical encryption | Additional protection needed |
|---|---|---|
| Confidentiality | Classical ciphers are vulnerable to cryptanalysis and are too weak for sensitive modern records. | Strong, modern encryption and secure key management. |
| Integrity | Encryption alone does not reliably detect tampering. | A secure integrity-verification mechanism. |
| Authentication | A successfully decrypted message does not identify its sender. | Reliable user and message-origin authentication. |
| Availability | Encryption cannot prevent service outages or denial-of-service attacks. | Backups, recovery procedures and availability safeguards. |
| Non-repudiation | Shared-key encryption cannot independently prove which key holder created a message. | Individually attributable, verifiable approval and audit mechanisms. |

## 7. Conclusion

The analysis shows that all five security goals are relevant to the healthcare network, but their priorities vary by function. Integrity and authentication are especially critical during prescription transmission because altered or fraudulent instructions can directly endanger patients. Confidentiality is essential across all three functions, while availability is necessary to support timely healthcare services.

Classical ciphers can provide only a basic and limited form of confidentiality. They do not independently guarantee integrity, authentication, availability or non-repudiation. Therefore, successful decryption must not be treated as proof that a message is genuine or unmodified. A secure healthcare system requires encryption to be combined with appropriate integrity verification, authentication, access control, accountability and availability measures.