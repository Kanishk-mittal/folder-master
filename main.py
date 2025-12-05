import os
import sys
import argparse
from finder import parse_folder, loadConfig


def delete_empty_folders(directory, verbose=False):
    """
    Delete empty folders in the given directory
    
    :param directory: the directory to check for empty folders
    :param verbose: whether to print verbose output
    """
    for root, dirs, files in os.walk(directory, topdown=False):
        for dir_name in dirs:
            dir_path = os.path.join(root, dir_name)
            try:
                if not os.listdir(dir_path):  # Check if directory is empty
                    os.rmdir(dir_path)
                    if verbose:
                        print(f"Deleted empty folder: {dir_path}")
            except Exception as e:
                if verbose:
                    print(f"Error deleting {dir_path}: {e}")


def process_directory(directory, args, parent_config=None):
    """
    Process a directory with folder master
    
    :param directory: the directory to process
    :param args: command line arguments
    :param parent_config: configuration from parent directory
    """
    if args.verbose:
        print(f"\nProcessing directory: {directory}")
    
    # Load and potentially inherit config
    current_config = loadConfig(directory, args.verbose)
    
    # Parse and clean the folder
    parse_folder(directory, args.showConfirmation, args.verbose, parent_config)
    
    # Process child folders if formatChildren is enabled
    if args.formatChildren and current_config:
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isdir(item_path) and item != '.git':
                # Pass current config as parent config for children
                process_directory(item_path, args, current_config)


def main(args):
    # Convert path to absolute path
    target_path = os.path.abspath(args.path)
    
    if not os.path.isdir(target_path):
        print(f"Error: {target_path} is not a valid directory.")
        sys.exit(1)
    
    if args.verbose:
        print(f"Starting Folder Master on: {target_path}")
        print(f"Verbose mode: enabled")
        print(f"Confirmation mode: {'enabled' if args.showConfirmation else 'disabled'}")
        print(f"Format children: {'enabled' if args.formatChildren else 'disabled'}")
        print(f"Delete empty folders: {'enabled' if args.deleteEmptyFolders else 'disabled'}")
    
    # Process the directory
    process_directory(target_path, args)
    
    # Delete empty folders if requested
    if args.deleteEmptyFolders:
        if args.verbose:
            print("\nDeleting empty folders...")
        delete_empty_folders(target_path, args.verbose)
    
    if args.verbose:
        print("\nFolder Master completed!")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description="Folder Master - Organize your folders based on JSON configuration.")
    parser.add_argument("--path", type=str, default='./', help="Path to the file or directory.")
    parser.add_argument("--verbose", action='store_true', help="Display all the directories being checked and the folder marked for deletion.")
    parser.add_argument("--deleteEmptyFolders", action='store_true', help="Delete empty folders after cleaning.")
    parser.add_argument("--formatChildren", action='store_true', help="Format child folders according to their configuration if present else use the parent's config.")
    parser.add_argument("--showConfirmation", action='store_true', help="Show a list of folders marked for deletion and ask for confirmation before proceeding.")

    args = parser.parse_args()
    main(args)