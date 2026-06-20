🔒 SecureVault Web
Secure File Encryption & Integrity Verification Platform

# SecureVault Web

## Overview

SecureVault Web is a secure file encryption and decryption platform built using Python and Flask. The application allows users to upload files, encrypt them using password-based cryptography, and securely decrypt them when needed.

The project also implements SHA-256 integrity verification to ensure that decrypted files have not been modified or corrupted.

---

## Features

* Secure file encryption
* Secure file decryption
* Password-based key generation
* AES/Fernet cryptography
* SHA-256 integrity verification
* File upload and download
* Browser-based user interface
* Error handling for invalid passwords and corrupted files

---

## Screenshots

### ### Home Page
![Home Page](screenshots/home.png)

### Encryption Success
![Encryption](screenshots/encrypt_success.png)

### Integrity Verification
![Integrity](screenshots/decrypt_success.png)

### Encrypted Output
![Encrypted Output](screenshots/sample_enc.png)

### End-to-End Workflow
![Workflow](screenshots/workflow.png)

---

## Technologies Used

* Python
* Flask
* Cryptography Library
* HTML
* CSS
* Git
* GitHub

---

## Project Structure

SecureVaultWeb/

├── app.py

├── encryption/

│   ├── encryptor.py

│   ├── decryptor.py

│   └── key_manager.py

├── utils/

│   └── hash_utils.py

├── uploads/

├── encrypted_files/

├── decrypted_files/

├── templates/

├── static/

└── README.md

---

## Security Features

### Encryption

Files are encrypted using Fernet symmetric encryption, which is built on AES-based cryptographic primitives.

### Password-Derived Keys

Encryption keys are generated from user passwords and random salts.

### Integrity Verification

SHA-256 hashes are used to verify that decrypted files match the original content.

---

## Installation

1. Clone the repository

2. Install dependencies

pip install -r requirements.txt

3. Run the application

python app.py

4. Open

http://127.0.0.1:5000

---

## Future Enhancements

* Drag-and-drop file uploads
* Improved user interface
* File metadata display
* User authentication
* Cloud deployment

---

## Author

Kaavya Venkateswaran
