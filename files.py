def main():
    # Ask user for input filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening the file
        with open(filename, "r") as file:
            content = file.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create new filename for the modified version
        new_filename = "modified_" + filename

        # Write the modified content into the new file
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"Modified file has been written as: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
# This script reads a file, modifies its content, and writes the modified content to a new file.