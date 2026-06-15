import os
from cryptography.fernet import Fernet
from encryption.key_manager import generate_key


def encrypt_file(filepath, password):

    key, salt = generate_key(password)

    fernet = Fernet(key)

    with open(filepath, "rb") as file:
        data = file.read()

    encrypted_data = fernet.encrypt(data)

  
    filename = os.path.basename(filepath)

    output_path = os.path.join(
        "encrypted_files",
        filename + ".enc"
)

    with open(output_path, "wb") as file:
        file.write(salt + encrypted_data)

    return output_path