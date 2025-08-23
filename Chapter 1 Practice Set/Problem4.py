# Write a python program to print the contents of a directory using the os module

import os

def print_directory_contents(directory_path):
    try:
        contents = os.listdir(directory_path)
        print(f"Contents of directory '{directory_path}':")

        for item in contents:
            full_path=os.path.join(directory_path,item)
            if os.path.isfile(full_path):
                print(f" File: {item}")
            elif os.path.isdir(full_path):
                print(f" Directory: {item}")
            else:
                print(f" Other: {item}")

    except FileNotFoundError:
        print(f"Error: Directory '{directory_path}' not found")
    except Exception as e:
        print(f"An error occurred: {e}")

    print_directory_contents(".")



