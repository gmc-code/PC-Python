"""Bytes2: worked examples from the bytes2 page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# More Worked Examples
# ------------------------------------------------------------
print("\n=== More Worked Examples ===")

data = b"banana"
print(data.count(b"an"))
print(data.find(b"nan"))
print(data.replace(b"b", b"B"))
print(data.upper())
print(data)                   # unchanged

csv_line = b"Ava,13,Blue"
parts = csv_line.split(b",")
print(parts)
print(parts[0].decode(), int(parts[1]) + 1)
