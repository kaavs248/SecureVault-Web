import os
from cryptography.fernet import Fernet, InvalidToken
from encryption.key_manager import generate_key


def decrypt_file(filepath, password):

    with open(filepath, "rb") as file:
        data = file.read()

    salt = data[:16]
    encrypted_data = data[16:]

    key, _ = generate_key(password, salt)

    fernet = Fernet(key)

    try:
        decrypted_data = fernet.decrypt(encrypted_data)

    except InvalidToken:
        return None


    filename = os.path.basename(filepath)

    filename = filename.replace(".enc", "_decrypted")

    output_path = os.path.join(
        "decrypted_files",
        filename
)

    with open(output_path, "wb") as file:
        file.write(decrypted_data)

    return output_path