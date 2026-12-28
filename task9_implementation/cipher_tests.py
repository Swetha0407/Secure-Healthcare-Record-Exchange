import math, string, time
A=string.ascii_uppercase
A36=A+string.digits

def caesar(s,k=3):
    return ''.join(chr((ord(c)-65+k)%26+65) if c in A else chr((ord(c)-97+k)%26+97) if c in A.lower() else c for c in s)
def caesar_dec(s,k=3): return caesar(s,-k)
KEY='QWERTYUIOPASDFGHJKLZXCVBNM'
def mono(s,dec=False):
    src=KEY if dec else A; dst=A if dec else KEY
    return s.translate(str.maketrans(src+src.lower(),dst+dst.lower()))
def vig(s,key='HEALTH',dec=False):
    out=[]; j=0
    for c in s:
        if c in A or c in A.lower():
            base=65 if c.isupper() else 97; shift=ord(key[j%len(key)].upper())-65
            out.append(chr((ord(c)-base+(-shift if dec else shift))%26+base)); j+=1
        else: out.append(c)
    return ''.join(out)
def col_enc(s,key='HOSPITAL'):
    order=sorted(range(len(key)),key=lambda i:(key[i],i))
    return ''.join(s[i::len(key)] for i in order)
def col_dec(s,key='HOSPITAL'):
    w=len(key); rows,extra=divmod(len(s),w); cols=['']*w; p=0
    for c in sorted(range(w),key=lambda i:(key[i],i)):
        n=rows+(c<extra); cols[c]=s[p:p+n]; p+=n
    return ''.join(cols[c][r] for r in range(rows+(extra>0)) for c in range(w) if r<len(cols[c]))
# Hill cipher uses A-Z,0-9 and 3-character blocks. Non-alphanumeric characters are omitted.
HK=((5,8,17),(6,9,4),(2,7,3))
def det3(m):
    return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
def inv36(m):
    d=det3(m)%36
    if math.gcd(d,36)!=1: raise ValueError('Key is not invertible mod 36')
    cof=[]
    for r in range(3):
        row=[]
        for c in range(3):
            x=[i for i in range(3) if i!=r]; y=[j for j in range(3) if j!=c]
            row.append(((-1)**(r+c))*(m[x[0]][y[0]]*m[x[1]][y[1]]-m[x[0]][y[1]]*m[x[1]][y[0]]))

        cof.append(row)
    adj = [[cof[c][r] for c in range(3)] for r in range(3)]
    inv_det = pow(d, -1, 36)
    return [[(inv_det * adj[r][c]) % 36 for c in range(3)] for r in range(3)]

def hill_enc(s):
    clean = ''.join(c for c in s.upper() if c in A36)
    padding = (-len(clean)) % 3
    clean += 'X' * padding
    out = ''
    for i in range(0, len(clean), 3):
        block = [A36.index(c) for c in clean[i:i+3]]
        encrypted = [
            sum(HK[r][c] * block[c] for c in range(3)) % 36
            for r in range(3)
        ]
        out += ''.join(A36[n] for n in encrypted)
    return out, len(clean) - padding

def hill_dec(s, original_length):
    inv = inv36(HK)
    clean = ''.join(c for c in s.upper() if c in A36)
    if len(clean) % 3:
        raise ValueError("Ciphertext length must be divisible by 3")
    out = ''
    for i in range(0, len(clean), 3):
        block = [A36.index(c) for c in clean[i:i+3]]
        decrypted = [
            sum(inv[r][c] * block[c] for c in range(3)) % 36
            for r in range(3)
        ]
        out += ''.join(A36[n] for n in decrypted)
    return out[:original_length]

def frequency_analysis(s):
    letters = [c.upper() for c in s if c.upper() in A]
    total = len(letters)
    return sorted(
        ((c, letters.count(c), round(letters.count(c) / total, 4))
         for c in A),
        key=lambda item: item[1], reverse=True
    ) if total else []

def caesar_bruteforce(s):
    return [(k, caesar_dec(s, k)) for k in range(26)]

def make_plaintext(n):
    seed = "PATIENT RECORD PT20481 NEEDS SECURE TRANSFER. PRESCRIPTION AMOX 500MG. "
    return (seed * (n // len(seed) + 1))[:n]

def run_tests():
    print("=" * 65)
    print("TASK 9 - CIPHER CORRECTNESS TESTS")
    print("=" * 65)

    cases = [
        "PT-20481, AMOX 500MG. Take 1 tablet twice daily!",
        "Patient ID: PT-20481; dosage = 500MG; room #12.",
        "A",
        "",
        "ABCDEF"
    ]

    schemes = [
        ("Caesar", caesar, caesar_dec),
        ("Monoalphabetic", mono, lambda s: mono(s, True)),
        ("Vigenere", vig, lambda s: vig(s, dec=True)),
        ("Columnar", col_enc, col_dec)
    ]

    for name, encrypt, decrypt in schemes:
        passed = all(decrypt(encrypt(message)) == message for message in cases)
        print(f"{name:<20}: {'PASS' if passed else 'FAIL'}")

    print("\nHill cipher tests (A-Z, 0-9):")
    hill_cases = [
        "PT20481AMOX500MG",
        "PATIENTRECORD",
        "A",
        "ABC",
        "ABCD",
        "PT-20481, AMOX 500MG!"
    ]

    for message in hill_cases:
        clean = ''.join(c for c in message.upper() if c in A36)
        encrypted, original_length = hill_enc(message)
        decrypted = hill_dec(encrypted, original_length)
        print(f"{message!r}: {'PASS' if decrypted == clean else 'FAIL'}")

    print("\nIDENTICAL PLAINTEXT-SIZE TESTS")
    print("=" * 65)

    for size in (100, 1000, 10000, 100000):
        message = make_plaintext(size)
        print(f"\nPlaintext size: {len(message)} characters")

        for name, encrypt, decrypt in schemes:
            start = time.perf_counter()
            cipher = encrypt(message)
            recovered = decrypt(cipher)
            elapsed = time.perf_counter() - start
            print(
                f"{name:<20} "
                f"Round trip: {recovered == message} "
                f"Time: {elapsed:.6f}s"
            )

        start = time.perf_counter()
        cipher, original_length = hill_enc(message)
        recovered = hill_dec(cipher, original_length)
        expected = ''.join(c for c in message.upper() if c in A36)
        elapsed = time.perf_counter() - start
        print(
            f"{'Hill (mod 36)':<20} "
            f"Round trip: {recovered == expected} "
            f"Time: {elapsed:.6f}s"
        )

    print("\nCRYPTANALYSIS DEMONSTRATION")
    sample = "THE PATIENT RECORD PT20481 NEEDS SECURE TRANSFER"
    print("Frequency analysis:", frequency_analysis(sample)[:5])

    encrypted = caesar(sample, 3)
    print("Caesar brute-force candidates:")
    for key, candidate in caesar_bruteforce(encrypted):
        if key in (1, 2, 3, 4, 5):
            print(f"Key {key}: {candidate}")

    determinant = det3(HK)
    print("\nHill determinant:", determinant)
    print("Determinant mod 36:", determinant % 36)
    print("GCD(det, 36):", math.gcd(determinant, 36))
    print("Hill key invertible:", math.gcd(determinant, 36) == 1)

if __name__ == "__main__":
    run_tests()
