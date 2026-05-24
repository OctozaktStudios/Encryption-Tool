import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480_000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

action = int(input("1=Encrypt,2=Decrypt: "))

if action == 2: #decrypt
    print("debug: decrypting")
    input_file = input("Enter the file you would like to decrypt: ")
    output_file = input("Enter the name of the decrypted file output: ")

    password = input("Enter the decryption password: ")

    try:
        with open(input_file, "rb") as f:
            file_content = f.read()
        salt = file_content[:16]
        encrypted_data = file_content[16:]
    
        key = derive_key(password, salt)
        fernet = Fernet(key)
    
        decrypted_data = fernet.decrypt(encrypted_data)
        with open(output_file, "wb") as f:
            f.write(decrypted_data)
        
        print(f"\nSuccess! Your file has been decrypted and saved as '{output_file}'.")

    except FileNotFoundError:
        print(f"\nError: Could not find the file '{input_file}' in this folder.")
    except Exception:
        print("\nDecryption failed. The password was wrong or the file is corrupted.")
else: #encrypt
    print("debug: encrypting")
    input_file = input("Enter Desired file path (for encryption): ")
    output_file = input("Enter Desired file path (for output file): ")
    password = input("Create a password for your friend: ")

    with open(input_file, "rb") as f:
        file_data = f.read()
    salt = os.urandom(16)

    key = derive_key(password, salt)
    fernet = Fernet(key)
    encrypted_data = fernet.encrypt(file_data)
    with open(output_file, "wb") as f:
        f.write(salt)
        f.write(encrypted_data)

    print(f"Done! Send '{output_file}' and the password to your friend.")
