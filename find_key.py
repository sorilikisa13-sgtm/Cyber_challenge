# Optional helper for the ASTU Mission 04 practice challenge.
# It tests single-byte keys against this known challenge ciphertext.

ciphertext = bytes.fromhex(
    "4b595e5f6f695152455875444f4f4e59754b75414f5357"
)

for key in range(256):
    plaintext = bytes(byte ^ key for byte in ciphertext)
    try:
        message = plaintext.decode("ascii")
        if message.startswith("astuEC{") and message.endswith("}"):
            print("Recovered key:", key)
            print("Recovered plaintext:", message)
    except UnicodeDecodeError:
        pass
