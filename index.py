def modify_file_content(content):
    """Modify the file content (example: convert text to uppercase)."""
    return content.upper()


def file_read_write():
    try:
        input_filename = input("Enter the name of the file to read: ")

        with open(input_filename, "r") as infile:
            content = infile.read()

        modified_content = modify_file_content(content)

        output_filename = input("Enter the name of the new file to save changes: ")

        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"🎉 File processed successfully! Modified content saved in '{output_filename}'.")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("⚠️ Error: You don’t have permission to read/write this file.")
    except Exception as e:
        print(f"⚡ Unexpected error: {e}")



file_read_write()