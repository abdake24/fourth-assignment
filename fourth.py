filename = input("Enter the filename to read: ")

try:
    # Read the original file
    with open(filename, "r") as infile:
        content = infile.read()

    # Modify the content
    processed_content = content.lower()

    # Write to a new file
    with open("modified_output.txt", "w") as outfile:
        outfile.write(processed_content)

    print("Success! Modified file created as 'modified_output.txt'.")

except FileNotFoundError:
    print("Error: The file does not exist.")

except PermissionError:
    print("Error: You do not have permission to read this file.")

except Exception as e:
    print(f"Unexpected error: {e}")
