try:
    # Attempt to open a file and read its contents
    file = open("example.txt", "r")
    content = file.read()

except FileNotFoundError:
    # Handle the case where the file does not exist
    print("The file was not found.")

except IOError:
    # Handle other I/O errors
    print("An I/O error occurred.")

else:
    # If no exception was raised, print the content
    print("File content:")
    print(content)

finally:
    # Ensure that the file is closed
    try:
        file.close()

    except NameError:
        print("The file was never opened")

    except Exception as e:
        print(f"Some error occurred: {e}")