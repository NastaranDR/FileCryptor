from cryptography.fernet import Fernet  # A library for encrypting files
import os


def encryptor(file_path):
    if not os.path.exists(file_path):
        print("File not found!")
        return

    with open(file_path, "rb") as file:
        original_file = file.read()

    key = Fernet.generate_key()  # generate key
    # save generated key in secret.key file.
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
        key_file.close()

    encrypted_file = Fernet(key).encrypt(original_file)  # encrypt the file

    with open("encrypted_file.enc", "wb") as file:
        file.write(encrypted_file)


def decryptor(file_path):
    if not os.path.exists(file_path):
        print("File not found!")
        return

    with open("secret.key", "rb") as key_file:
        key = key_file.read()

    with open(file_path, "rb") as file:
        encrypted_file = file.read()

    decrypted_file = Fernet(key).decrypt(encrypted_file)

    with open("decrypted_file.txt", "wb") as file:
        file.write(decrypted_file)


def secure_delete(file_path):
    try:

        file_size = os.path.getsize(file_path)

        with open(file_path, "r+b") as file:  # Both reading and writing to the file
            for _ in range(3):  # Overwrite file 3 times
                file.seek(0)  # Go to the beginning of the file
                file.write(os.urandom(file_size))  # Write random data
        os.remove(file_path)  # Delete the file
        print(f"File {file_path} securely deleted.")

    except Exception as e:
        print(f"File deletion failed: {e}")


"""
Why do we write random data over the key file before deleting it?

When we delete a file, only the path to the file is actually deleted from the operating system,
but the contents of the file still remain on the disk.
If the file is deleted and you do nothing with the data,
someone who has access to the disk (using file recovery tools) can recover the file 
and access the information inside it.

"""
