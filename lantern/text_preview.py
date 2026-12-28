import sys

original = "  Books Due?  "
if len(sys.argv) > 1:
    original = sys.argv[1]

display = original.strip()
key = display.casefold()

print("Original =", repr(original))
print("Display =", repr(display))
print("Search key =", repr(key))
print("Key length =", len(key))
