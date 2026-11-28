"""Bytes and bytearrays: examples.

bytes      - a fixed (immutable) sequence of numbers from 0 to 255
bytearray  - the same, but it can be changed (mutable)

Commonly used methods (they work on both types):
    decode()        bytes -> str
    count(sub)      how many times sub appears
    strip()         remove spaces from both ends
    split(sep)      break into a list
    startswith(x)   True if it starts with x
    endswith(x)     True if it ends with x
    find(sub)       position of sub, or -1
    index(sub)      like find(), but ValueError if missing
    replace(a, b)   swap a for b
"""

# ---------------------------------------------------------------
# Making bytes
# ---------------------------------------------------------------
print("--- Making bytes ---")
data = b"Hello"                     # b prefix makes bytes
print(data, type(data))
print(data[0])                      # 72  (indexing gives a number)
print(list(data))                   # [72, 101, 108, 108, 111]
print(bytes([72, 105]))             # b'Hi'
print(bytes(3))                     # b'\x00\x00\x00'

# ---------------------------------------------------------------
# str <-> bytes
# ---------------------------------------------------------------
print("--- encode and decode ---")
text = "café"
encoded = text.encode("utf-8")
print(encoded)                      # b'caf\xc3\xa9'  (é takes 2 bytes)
print(len(text), len(encoded))      # 4 5
print(encoded.decode("utf-8"))      # café

print(ord("A"), chr(65))            # 65 A

# ---------------------------------------------------------------
# All the printable ASCII characters (codes 32 to 126)
# ---------------------------------------------------------------
print("--- Printable characters ---")
printable = bytes(range(32, 127))
print(printable)
print(printable[33])                # 65, which is the code for 'A'

# ---------------------------------------------------------------
# bytes methods (each returns a NEW object)
# ---------------------------------------------------------------
print("--- bytes methods ---")
word = b"  banana split  "
clean = word.strip()
print(clean)                        # b'banana split'
print(clean.count(b"a"))            # 3
print(clean.find(b"split"))         # 7
print(clean.replace(b"banana", b"apple"))
print(clean.split(b" "))            # [b'banana', b'split']
print(clean.startswith(b"ban"))     # True
print(clean.endswith(b"x"))         # False
print(clean.upper())                # b'BANANA SPLIT'

# ---------------------------------------------------------------
# bytearray can be changed
# ---------------------------------------------------------------
print("--- bytearray ---")
ba = bytearray(b"cat")
ba[0] = ord("b")                    # change the first byte
print(ba)                           # bytearray(b'bat')
ba.append(ord("s"))
print(ba)                           # bytearray(b'bats')
ba.extend(b"!!")
print(ba.decode())                  # bats!!

# bytes cannot be changed
fixed = b"cat"
try:
    fixed[0] = 98
except TypeError as error:
    print("TypeError:", error)

# ---------------------------------------------------------------
# A simple secret code: shift each capital letter by 3
# ---------------------------------------------------------------
print("--- Caesar shift ---")
secret = bytearray(b"HELLO")
for i in range(len(secret)):
    secret[i] = (secret[i] - 65 + 3) % 26 + 65
print(secret.decode())              # KHOOR

# To see every method a bytes object has, uncomment these lines:
# print(dir(b"example"))
# help(bytes)
