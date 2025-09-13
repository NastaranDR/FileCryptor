# FileCryptor - A Python File Encryption, Decryption and Secure Deletion Tool

FileCryptor is a Python tool that allows you to encrypt, decrypt, and securely delete files using the `cryptography` library. The tool supports three main operations:

- **Encrypting** a file with a generated key.
- **Decrypting** an encrypted file using the key.
- **Securely deleting** a file by overwriting it with random data before removal.

## Features

- **Encryption**: Encrypts a file using the `Fernet` symmetric encryption algorithm and saves the encrypted content to a new file.
- **Decryption**: Decrypts an encrypted file using a previously generated key.
- **Secure Deletion**: Overwrites the file content with random data multiple times and then removes the file securely to prevent recovery.

## Prerequisites

- Python 3.x installed on your system.
- The required Python libraries installed:

  - `cryptography`

  To install the necessary dependencies, run:

  ```bash
  pip install cryptography
  ```
