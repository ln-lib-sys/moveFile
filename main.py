import os
import shutil
from pathlib import Path
import argparse

def move_files_with_structure(file_list_path, destination_root):
    """
    Reads a list of files from a text file and moves them to a destination,
    preserving their relative folder structure from the source root.

    Args:
        file_list_path (str): Path to the text file containing the list of files.
        destination_root (str): The root directory where files will be moved.
    """
    print("Destination Root:", destination_root)

    with open(file_list_path, 'r') as f:
        for line in f:
            #Get File Directory Path
            filename = Path(line.rstrip())
            drive, directory_path = os.path.splitdrive(filename)
            print(directory_path)
            destination_filepath = destination_root+directory_path
            print(destination_filepath)
            # Create destination directory if it doesn't exist
            destination_dir = os.path.dirname(destination_filepath)
            if not os.path.exists(destination_dir):
                os.makedirs(destination_dir)

            # Move the file

            try:
                shutil.move(filename, destination_filepath)
                print(f"Moved: {filename} to {destination_filepath}")
            except FileNotFoundError:
                print(f"Error: File not found - {filename}")
            except Exception as e:
                print(f"Error moving {filename}: {e}")




if __name__ == "__main__":
    #Read the file list from argument
    parser = argparse.ArgumentParser(description="Read and print content of a specified file.")
    parser.add_argument("filename", type=str, help="The path to the file to be read.")
    args = parser.parse_args()

    file_list_file = args.filename
    destination_directory = "W:\RTHK_backup" # Replace with your actual destination root

    move_files_with_structure(file_list_file,destination_directory)
