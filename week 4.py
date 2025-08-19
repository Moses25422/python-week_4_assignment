def file_operations():
    try:
        filename = input("Enter the filename to read: ")
        
        with open(filename, 'r') as file:
            content = file.read()
        modified_content = content.upper()
        new_filename = f"modified_{filename}"
        
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
        
        print(f"Success! Modified content saved to {new_filename}")
        
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'.")
    except IOError as e:
        print(f"Error: Could not read the file '{filename}'. {str(e)}")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    file_operations()