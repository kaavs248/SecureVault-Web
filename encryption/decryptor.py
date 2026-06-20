import os
from cryptography.fernet import Fernet, InvalidToken

from encryption.key_manager import generate_key
from utils.hash_utils import calculate_hash


def decrypt_file(filepath, password):

    with open(filepath, "rb") as file:
        data = file.read()

    try:
        parts = data.split(b"\n", 1)

        stored_hash = parts[0].decode()

        remaining = parts[1]

        salt = remaining[:16]

        encrypted_data = remaining[16:]

    except Exception:
        return None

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

    new_hash = calculate_hash(output_path)

    if new_hash == stored_hash:
        integrity_status = "✅ Integrity Verified"
    else:
        integrity_status = "❌ Integrity Check Failed"

    return output_path, integrity_status