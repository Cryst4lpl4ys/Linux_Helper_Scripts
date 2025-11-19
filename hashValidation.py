import hashlib
import base64
import getpass
import sys
import os

# ================== Banner ==================
banner = r"""
======================================================================
|                                                                    |
|                         ✦ H A S H _ V A L I D A T O R ✦           |
|       |\__/,|   (`\     ✦ by V1nyl1c1ous ✦                         |
|     _.| o o |_   ) )                                                |
====(((===(((=========================================================
"""

# ================== PBKDF2-HASH ==================
def pbkdf2_sha256(password: str, salt: bytes, iterations: int) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        iterations
    )

# ================== MAIN ==================
def main():
    # Display banner
    print(banner)
    print("This script checks if the entered password")
    print("generates a hash that matches the value")
    print("stored in hash.txt")
    print()
    print("==========================================")
    print()
    
    # Read hash from hash.txt
    try:
        with open("hash.txt", "r", encoding="utf-8") as f:
            hash_line = f.read().strip()
    except FileNotFoundError:
        print("Error: hash.txt not found.")
        sys.exit(1)

    # Expected format: sha256:<iterations>:<salt_b64>:<hash_b64>
    try:
        algo, iterations, salt_b64, hash_b64 = hash_line.split(":")
    except ValueError:
        print("Error: hash.txt is not in the expected format:")
        print("sha256:<iterations>:<salt_base64>:<hash_base64>")
        sys.exit(1)

    iterations = int(iterations)
    salt = base64.b64decode(salt_b64)
    expected_hash = base64.b64decode(hash_b64)

    # Ask for password
    pw = getpass.getpass("Enter password: ")

    # Calculate hash
    calc_hash = pbkdf2_sha256(pw, salt, iterations)
    calc_hash_hex = calc_hash.hex()
    salt_hex = salt.hex()

    # Hashcat-compatible hash
    hashcat_hash = f"$pbkdf2-sha256${iterations}${salt_hex}${calc_hash_hex}"

    # ===== Clear Screen & display final output =====
    os.system('cls' if os.name == 'nt' else 'clear')
    print(banner)

    # Display results
    print("\n=== VALIDATION ===")
    if calc_hash == expected_hash:
        print("🎉 PASSWORD MATCHES!")
    else:
        print("❌ PASSWORD DOES NOT MATCH!")

    print("\n=== HASH OVERVIEW ===")
    print(f"{'CTF-Hash (Base64):':22} {hash_line}")
    print(f"{'Hashcat-Hash (HEX):':22} {hashcat_hash}")

if __name__ == "__main__":
    main()
