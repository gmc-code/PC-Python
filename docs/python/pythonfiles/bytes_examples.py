"""Bytes: worked examples from the bytes page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Characters are stored as numbers
# ------------------------------------------------------------
print("\n=== Example 1: Characters are stored as numbers ===")

word = "Cat"
for letter in word:
    print(letter, ord(letter))

data = word.encode()
print(data)
print(list(data))


# ------------------------------------------------------------
# Example 2: Numbers back into characters
# ------------------------------------------------------------
print("\n=== Example 2: Numbers back into characters ===")

codes = [80, 121, 116, 104, 111, 110]
print(bytes(codes))
print(bytes(codes).decode())

message = ""
for n in codes:
    message += chr(n)
print(message)


# ------------------------------------------------------------
# Example 3: bytes cannot change, bytearray can
# ------------------------------------------------------------
print("\n=== Example 3: bytes cannot change, bytearray can ===")

fixed = b"cat"
try:
    fixed[0] = 98
except TypeError as error:
    print("bytes error:", error)

flexible = bytearray(b"cat")
flexible[0] = ord("b")
flexible.append(ord("s"))
print(flexible)
print(flexible.decode())


# ------------------------------------------------------------
# Example 4: Some characters take more than one byte
# ------------------------------------------------------------
print("\n=== Example 4: Some characters take more than one byte ===")

for text in ["hi", "café", "😀"]:
    encoded = text.encode("utf-8")
    print(text, len(text), "characters,", len(encoded), "bytes", encoded)


# ------------------------------------------------------------
# Example 5: A simple secret code (Caesar shift)
# ------------------------------------------------------------
print("\n=== Example 5: A simple secret code (Caesar shift) ===")

secret = bytearray(b"HELLO")
for i in range(len(secret)):
    secret[i] = (secret[i] - 65 + 3) % 26 + 65   # shift each letter by 3
print(secret.decode())


# ------------------------------------------------------------
# Example 6: Looking at bytes in hexadecimal
# ------------------------------------------------------------
print("\n=== Example 6: Looking at bytes in hexadecimal ===")

data = b"Hi!"
print(data.hex())
print(bytes.fromhex("486921"))
