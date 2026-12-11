# ASTU Cryptography CTF – Mission 04: XOR
Author: Sori Likisa

## Introduction
In this mission, I worked on a single-byte XOR challenge. I found the key and wrote a Python program that asks the user for a key and hexadecimal ciphertext, then displays the decrypted message.

## Challenge Solution (when we enter this two thing in xor_decrpt.py  thos are key and ciphertext(HEX) Sequentially in the code we can get the flag below)
- Key: `42`
- ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357
- Decrypted message: `astuEC{xor_needs_a_key}`

## Python Program
The program gets the XOR key and ciphertext from the user. It converts the HEX input into bytes, applies XOR decryption, and displays the plaintext.

## Practice Test
I also tested the program with another input:
- Key: `7`
- Ciphertext: `6f626b6b68`
- Output: `hello`

## What I Learned
I learned how XOR encryption and decryption work, how to convert hexadecimal data into bytes, and how to write a Python program that accepts different inputs from the user.

## How to Run
On Windows, open a terminal in this folder and run:

```powershell
py xor_decrypt.py
```

## Screenshots
My screenshots are stored in the `screenshots` folder:
1. `01-key-discovery.png`
2. `02-challenge-decryption.png`
3. `03-practice-test.png`

