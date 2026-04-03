import sys

if len(sys.argv) != 2:
    print("Usage: ft_ancient_text.py <file>")
    sys.exit(1)

filename = sys.argv[1]

print("=== Cyber Archives Recovery ===")
print(f"Accessing file '{filename}'")

try:
    f = open(filename, "r")
    print("---")
    content = f.read()
    print(content, end="")
    print("---")
    f.close()
    print(f"File '{filename}' closed.")
except Exception as e:
    print(f"Error opening file '{filename}': {e}")
