"""Bytearrays2: worked examples from the bytearrays2 page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# More Worked Examples
# ------------------------------------------------------------
print("\n=== More Worked Examples ===")

ba = bytearray(b"cat")
ba[0] = ord("b")
print(ba)
ba.append(ord("s"))
print(ba)
ba.extend(b"!!")
print(ba)
ba.reverse()
print(ba.decode())
last = ba.pop()
print(last, chr(last))
print(bytes(ba))
