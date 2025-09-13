import argparse
from crypto import encryptor, decryptor, secure_delete


def main():
    parser = argparse.ArgumentParser(
        description="File Encryption and Decryption")
    parser.add_argument("action", choices=[
                        "encrypt", "decrypt", "delete"], help="Action to perform")
    parser.add_argument("file", help="File to process")
    args = parser.parse_args()

    if args.action == "encrypt":
        encryptor(args.file)
    elif args.action == "decrypt":
        decryptor(args.file)
    elif args.action == "delete":
        secure_delete(args.file)


if __name__ == "__main__":
    main()
