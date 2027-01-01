
# TASK 11 – RECOMMEND AND DEFEND THE FINAL DESIGN

## 1. Introduction

The proposed healthcare network connects one central hospital with 25 satellite clinics. It exchanges sensitive information such as patient records, diagnostic reports, prescriptions, laboratory results and billing details over a public network.

Based on the analysis and experiments conducted in the previous tasks, a layered security architecture is recommended. It combines encryption, access control, integrity verification, authentication, secure key management and auditing.

The design aims to protect patient confidentiality, prevent unauthorized modifications and provide secure communication between the central hospital and satellite clinics.

## 2. Recommended Security Design

The recommended design combines the Bell-LaPadula access control model with modern authenticated encryption for actual deployment.

### 2.1 Encryption Mechanism

Among the classical schemes evaluated, the Hill cipher and Vigenère cipher provide more complex encryption structures than Caesar and simple monoalphabetic substitution. However, the experimental analysis demonstrated that classical techniques remain vulnerable to cryptanalysis.

The product cipher combining monoalphabetic substitution and columnar transposition made the tested bigram attack more difficult than transposition alone. Nevertheless, it preserved single-letter frequency information and did not provide sufficient security for real patient records.

Therefore, classical ciphers are useful for academic evaluation but should not be used as the primary protection mechanism in an actual healthcare network.

For real deployment, AES-GCM is recommended because it provides confidentiality and integrity through authenticated encryption. It can detect unauthorized modification of encrypted patient records.

### 2.2 Bell-LaPadula Access Control

The Bell-LaPadula model is recommended for controlling access to confidential healthcare information.

The following security levels are used:

| Security Level | Personnel |
|---|---|
| Top Secret | Medical Director |
| Secret | Specialist Doctors |
| Confidential | Nurses and Laboratory Staff |
| Restricted | Billing and Front-Desk Staff |
| Public | Patients |

The model follows two important properties:

**Simple Security Property – No Read Up**

A user cannot access information classified above their security clearance.

**Star (*) Property – No Write Down**

A user cannot write information to a lower security classification level.

Compartments can additionally restrict access according to the type of information, such as diagnosis, laboratory results, prescriptions and billing information.

This ensures that users access only the information required for their assigned responsibilities.

### 2.3 Integrity and Authentication

Encryption alone does not establish the identity of the sender or prevent every form of unauthorized activity.

The proposed system therefore uses:

- Authentication to verify healthcare personnel and clinic identities.
- AES-GCM authentication tags to detect unauthorized changes to encrypted records.
- Role-based permissions combined with security clearance checks.
- Audit logs to record access, modifications and emergency operations.

These mechanisms help protect prescriptions, dosage information and laboratory results from unauthorized modification.

## 3. Justification Against Alternative Schemes

The previous tasks evaluated several classical encryption techniques.

| Scheme | Observed Limitation | Evaluation |
|---|---|---|
| Caesar Cipher | Small key space and easy brute-force recovery | Very weak |
| Monoalphabetic Substitution | Preserves letter-frequency patterns | Vulnerable to frequency analysis |
| Vigenère Cipher | Repeating key patterns can be identified using Kasiski examination and IOC | More resistant than simple substitution, but vulnerable |
| Columnar Transposition | Preserves character frequencies and can be attacked through key-order testing | Limited resistance |
| Hill Cipher | Mathematical structure can be exploited through known-plaintext attacks | More complex, but not secure for modern use |
| Product Cipher | Combining substitution and transposition complicates some attacks but retains statistical weaknesses | Better against the tested attack, but insufficient for real deployment |

The experiments showed that the Caesar cipher could be recovered through brute-force testing. Frequency analysis exposed weaknesses in monoalphabetic substitution, while Kasiski examination and the Index of Coincidence helped analyse the repeating-key structure of the Vigenère cipher.

The columnar transposition experiment demonstrated that rearranging character positions does not remove letter-frequency information. In Task 7, the transposition-only ciphertext was recovered through brute-force column-order testing, whereas the combined product cipher was not recovered using the same bigram-scoring attack.

The Hill cipher provided a more mathematical encryption approach, but its security depends on the secrecy of the key and the difficulty of recovering it through known plaintext.

These findings support the conclusion that no evaluated classical scheme provides sufficient protection for sensitive patient records in a real public-network environment.

## 4. Key Distribution Across 25 Satellite Clinics

Secure key distribution is an important requirement because the healthcare network consists of one central hospital and 25 satellite clinics.

Using one common encryption key across all clinics would create a major security risk. If one clinic's key were compromised, communications involving other clinics could also become vulnerable.

The following key-management approach is recommended:

1. Each satellite clinic should receive its own unique cryptographic credentials.
2. Keys should be generated and managed through a centralized key-management system.
3. Communication between a clinic and the central hospital should use authenticated secure sessions.
4. Access to cryptographic keys should be restricted to authorized services and administrators.
5. Keys should be rotated periodically and immediately revoked if compromise is suspected.
6. Backups of critical key-management information should be securely maintained.
7. All key creation, distribution, rotation and revocation activities should be recorded in audit logs.

A compromise at one satellite clinic should not automatically expose the encryption credentials of the remaining clinics.

## 5. Usability for Rural Healthcare Clinics

Rural clinics may have limited computing resources and personnel with basic technical knowledge. Therefore, the security system must be simple to operate without requiring healthcare workers to perform manual encryption.

The proposed system should provide:

- A simple application interface for sending and receiving patient records.
- Automatic encryption before transmission.
- Automatic decryption for authorized recipients.
- Secure login and role-based access permissions.
- Clear notifications when access is denied or suspicious activity is detected.
- Minimal manual key handling by doctors, nurses and administrative staff.
- Periodic staff training and simple recovery procedures.

The system should also support secure local storage and controlled synchronization when network connectivity is temporarily unavailable.

## 6. Residual Risks and Limitations

Even with the recommended security architecture, certain risks remain.

| Risk | Possible Impact | Mitigation |
|---|---|---|
| Insider misuse | Unauthorized access or disclosure of patient records | Least privilege, auditing and periodic access reviews |
| Compromised credentials | Impersonation of healthcare personnel | Multi-factor authentication and credential revocation |
| Key compromise | Exposure of encrypted information | Key rotation, secure storage and revocation |
| Network disruption | Delayed access to medical records | Secure backup and recovery mechanisms |
| Malware infection | Theft or modification of information | Endpoint protection, patching and monitoring |
| Emergency access misuse | Unauthorized disclosure through break-glass access | Time-limited permissions and mandatory auditing |

The Bell-LaPadula model primarily protects confidentiality. It does not independently guarantee data integrity, authentication or availability. Therefore, it must be supported by additional security mechanisms.

Emergency access should be provided through a controlled break-glass procedure. Such access must be limited to genuine medical emergencies, recorded in audit logs and reviewed afterward.

## 7. Are Classical Ciphers Acceptable for Real Patient Data?

Classical encryption techniques are valuable for understanding substitution, transposition, key spaces and cryptanalysis. However, they are not suitable as the primary protection mechanism for real patient information.

The experiments demonstrated several limitations:

- Small or predictable key spaces allow brute-force attacks.
- Repeated encryption patterns can reveal information about plaintext.
- Frequency analysis can expose substitution-based encryption.
- Known-plaintext attacks can exploit the mathematical structure of certain schemes.
- Classical encryption does not independently provide reliable authentication or integrity verification.

For a real healthcare network, modern authenticated encryption such as AES-GCM should be used instead.

The final architecture should combine encryption with strong authentication, access control, secure key management, integrity verification, audit logging and reliable backup procedures.

## 8. Final Recommended Architecture

The recommended healthcare security architecture consists of the following layers:

1. **User Authentication:** Verify the identity of doctors, nurses, laboratory staff and administrative personnel.
2. **Access Control:** Apply the Bell-LaPadula model with security levels and compartments.
3. **Data Encryption:** Use AES-GCM to encrypt patient records during storage and transmission.
4. **Integrity Protection:** Verify authentication tags to detect unauthorized modifications.
5. **Key Management:** Use centrally managed, clinic-specific cryptographic credentials.
6. **Monitoring and Auditing:** Record access attempts, record modifications and emergency operations.
7. **Backup and Recovery:** Maintain protected backups and procedures for restoring essential healthcare information.

## 9. Conclusion

Based on the mathematical analysis, implementation results and cryptanalytic experiments conducted throughout this assignment, a layered security architecture is recommended for the multi-hospital healthcare network.

The Bell-LaPadula model provides structured confidentiality control through security levels, compartments and restrictions on reading and writing information. However, access control alone cannot protect records during transmission or detect every unauthorized modification.

The classical encryption schemes evaluated in this assignment demonstrate different levels of resistance, but none provides sufficient security for protecting real patient information against modern threats.

Therefore, the final recommendation is to combine Bell-LaPadula access control with AES-GCM authenticated encryption, strong user authentication, centralized key management, integrity verification and continuous auditing.

This design offers stronger protection for patient confidentiality and record integrity while keeping the system manageable for healthcare personnel working across 25 satellite clinics, including clinics with limited technical resources.
