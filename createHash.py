import hashlib
import getpass
import os
import base64

def pbkdf2_sha256(password: str, salt: bytes, iterations: int) -> bytes:
    return hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        iterations
    )

banner = r"""
======================================================================
|                                                                   |
|                                ✦ H A S H _ C R E A T O R ✦       |
|       |\__/,|   (`\            ✦ by V1nyl1c1ous ✦                 |
|     _.| o o |_   ) )                                               |
====(((===(((=========================================================
"""

def main():
    print(banner)
    print("This script generates a PBKDF2-HMAC-SHA256 hash")
    print("and formats it directly for Hashcat.")
    print("The resulting hash will be saved in hash.txt in the current")
    print("directory of the script.\n")
    print("=======================================================\n")
    
    pw = getpass.getpass("Enter password: ")
    salt_input = input("Enter salt (leave empty = generate randomly): ")

    if salt_input.strip() == "":
        salt = os.urandom(16)
        print(f"Random salt generated (Base64): {base64.b64encode(salt).decode()}")
    else:
        try:
            salt = base64.b64decode(salt_input)
            print("Salt recognized as Base64.")
        except Exception:
            salt = salt_input.encode()
            print("Salt recognized as text → used as bytes.")

    iterations = int(input("Number of iterations (e.g., 100000): "))

    # Calculate hash
    hash_bytes = pbkdf2_sha256(pw, salt, iterations)

    # Encode Base64
    salt_b64 = base64.b64encode(salt).decode()
    hash_b64 = base64.b64encode(hash_bytes).decode()

    # Hashcat-compatible format
    hash_line = f"sha256:{iterations}:{salt_b64}:{hash_b64}"

    # Save to hash.txt
    with open("hash.txt", "w", encoding="utf-8") as f:
        f.write(hash_line)

    # ===== Clear Screen & final output =====
    os.system('cls' if os.name == 'nt' else 'clear')
    print(banner)
    print("=== Hashcat-Compatible Hash ===")
    print(hash_line)
    print("\n✓ 'hash.txt' has been created")
    print("Run Hashcat, for example:")
    print("hashcat -m 10900 -a 0 hash.txt wordlist.txt")

if __name__ == '__main__':
    main()
