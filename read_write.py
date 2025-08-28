try:
    with open("input.txt", "r") as infile:
        content = infile.read()

    modified_content = content.upper()  # convert to upper case

    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File processed successfully! Check output.txt")

except FileNotFoundError:
    print("Error: file not found.")
