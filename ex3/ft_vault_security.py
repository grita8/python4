def secure_archive(filename, mode="r", data=""):
    try:
        if mode == "r":
            with open(filename, "r") as f:
                content = f.read()
            return (True, content)

        elif mode == "w":
            with open(filename, "w") as f:
                f.write(data)
            return (True, "Content successfully written to file")

        else:
            return (False, "Invalid mode")

    except Exception as e:
        return (False, str(e))

print("=== Cyber Archives Security ===")

print("Using 'secure_archive' to read from a nonexistent file:")
print(secure_archive("/not/existing/file"))

print("Using 'secure_archive' to read from an inaccessible file:")
print(secure_archive("/etc/master.passwd"))

print("Using 'secure_archive' to read from a regular file:")
ok, content = secure_archive("ancient_fragment.txt")
print((ok, content))

print("Using 'secure_archive' to write previous content to a new file:")
if ok:
    print(secure_archive("new_file.txt", "w", content))
