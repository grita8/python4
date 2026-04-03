import sys

if len(sys.argv) != 2:
    print("Usage: ft_archive_creation.py <file>")
    sys.exit(1)

filename = sys.argv[1]

print("=== Cyber Archives Recovery & Preservation ===")
print(f"Accessing file '{filename}'")

try:
    f = open(filename, "r")
    print("---")
    content = f.read()
    print(content, end="")
    print("---")
    f.close()
    print(f"File '{filename}' closed.")

    print("Transform data:")
    print("---")
    lines = content.split("\n")
    new_content = ""

    for line in lines:
        if line != "":
            new_content += line + "#\n"

    print(new_content, end="")
    print("---")

    new_file = input("Enter new file name (or empty): ")

    if new_file == "":
        print("Not saving data.")
    else:
        try:
            f = open(new_file, "w")
            print(f"Saving data to '{new_file}'")
            f.write(new_content)
            f.close()
            print(f"Data saved in file '{new_file}'.")
        except Exception as e:
            print(f"Error opening file '{new_file}': {e}")

except Exception as e:
    print(f"Error opening file '{filename}': {e}")
