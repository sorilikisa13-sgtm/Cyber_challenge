# ASTU Cryptography CTF - Mission 04
# Single-byte XOR decryption tool

def xor_decrypt(ciphertext_hex, key):
    encrypted_bytes = bytes.fromhex(ciphertext_hex)
    decrypted_bytes = bytes(byte ^ key for byte in encrypted_bytes)
    return decrypted_bytes.decode("utf-8")


def main():
    print("=== XOR Decryption Tool ===")

    try:
        key = int(input("Enter XOR key (0-255): "))
        if not 0 <= key <= 255:
            print("Error: The key must be between 0 and 255.")
            return

        ciphertext = input("Enter ciphertext (HEX): ").strip()
        plaintext = xor_decrypt(ciphertext, key)
        print("Decrypted message:", plaintext)

    except ValueError:
        print("Error: Enter a valid key and hexadecimal ciphertext.")
    except UnicodeDecodeError:
        print("Error: The decrypted data is not valid UTF-8 text.")


if __name__ == "__main__":
    main()
