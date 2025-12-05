"""
This module will perform actual parsing 
"""

import json
import os
import pathspec
import shutil

def loadConfig(directory,verbose):
    """
    Docstring for loadConfig
    
    :param directory: the directory to load the config from
    :param verbose: whether to print verbose output
    """
    config_path = os.path.join(directory, '.foldermaster.json')
    if os.path.isfile(config_path):
        with open(config_path, 'r') as f:
            config = json.load(f)
        if verbose:
            print(f"Loaded config from {config_path}: {config}")
        return config
    else:
        if verbose:
            print(f"No config file found in {directory}")
        return None

def findFiles(directory, patterns):
    """
    Docstring for findFiles
    
    :param directory: the directory to search in
    :param patterns: the list of patterns to match files against
    """
    spec=pathspec.PathSpec.from_lines('gitignore', patterns)
    matched_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            rel_path = os.path.relpath(os.path.join(root, file), directory)
            if spec.match_file(rel_path):
                matched_files.append(os.path.join(root, file))
    return matched_files

def parse_folder(directory,confirmation,verbose=False,parent_config=None):
    """
    Docstring for parse_folder
    
    :param directory: the directory to parse
    :param confirmation: whether to ask for confirmation before deletion
    :param verbose: whether to print verbose output
    :param parent_config: the configuration inherited from the parent directory
    """
    currentConfig=loadConfig(directory,verbose)
    if currentConfig is None:
        currentConfig = parent_config
    else:
        if currentConfig.get("inherit", False) and parent_config is not None:
            # Merge parent config with current config
            merged_config = parent_config.copy()
            merged_config.update(currentConfig)
            currentConfig = merged_config
        
    if not currentConfig:
        if verbose:
            print(f"No configuration to apply in {directory}")
        return
    
    # based on the currentConfig creating spec for matching files
    deletion_list = findFiles(directory,currentConfig.get("delete", []))
    if verbose:
        print(f"Files marked for deletion in {directory}: {deletion_list}")
    if confirmation and deletion_list:
        print(f"Files to be deleted in {directory}:")
        for file in deletion_list:
            print(f" - {file}")
        user_input = input("Do you want to proceed with deletion? (y/n): ")
        if user_input.lower() != 'y':
            print("Deletion cancelled by user.")
            deletion_list = []
        else:
            print("Proceeding with deletion.")
    
    # Perform deletion
    for file_path in deletion_list:
        try:
            if os.path.isfile(file_path):
                os.remove(file_path)
                if verbose:
                    print(f"Deleted file: {file_path}")
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
                if verbose:
                    print(f"Deleted directory: {file_path}")
        except Exception as e:
            print(f"Error deleting {file_path}: {e}")

    # now check for the folders defined in the config
    folders_config = currentConfig.get("folders", {})
    
    for folder_name, patterns in folders_config.items():
        files = findFiles(directory, patterns)
        if files:
            # Create the destination folder if it doesn't exist
            dest_folder = os.path.join(directory, folder_name)
            os.makedirs(dest_folder, exist_ok=True)
            
            # Move files to the destination folder
            for file_path in files:
                try:
                    file_name = os.path.basename(file_path)
                    dest_path = os.path.join(dest_folder, file_name)
                    
                    # Handle filename conflicts
                    counter = 1
                    while os.path.exists(dest_path):
                        name, ext = os.path.splitext(file_name)
                        dest_path = os.path.join(dest_folder, f"{name}_{counter}{ext}")
                        counter += 1
                    
                    shutil.move(file_path, dest_path)
                    if verbose:
                        print(f"Moved {file_path} to {dest_path}")
                except Exception as e:
                    print(f"Error moving {file_path}: {e}")
    
    # Handle FormatGroups option
    if currentConfig.get("FormatGroups", False):
        # Get all files that haven't been moved yet
        all_files = []
        for root, dirs, files in os.walk(directory):
            # Skip subdirectories
            if root != directory:
                break
            for file in files:
                file_path = os.path.join(root, file)
                # Skip the config file
                if file != '.foldermaster.json':
                    all_files.append(file_path)
        
        # Group by extension
        for file_path in all_files:
            try:
                _, ext = os.path.splitext(file_path)
                if ext:
                    ext_folder = ext[1:]  # Remove the dot
                    dest_folder = os.path.join(directory, ext_folder)
                    os.makedirs(dest_folder, exist_ok=True)
                    
                    file_name = os.path.basename(file_path)
                    dest_path = os.path.join(dest_folder, file_name)
                    
                    # Handle filename conflicts
                    counter = 1
                    while os.path.exists(dest_path):
                        name, ext_part = os.path.splitext(file_name)
                        dest_path = os.path.join(dest_folder, f"{name}_{counter}{ext_part}")
                        counter += 1
                    
                    shutil.move(file_path, dest_path)
                    if verbose:
                        print(f"Moved {file_path} to {dest_path} (FormatGroups)")
            except Exception as e:
                print(f"Error processing {file_path} for FormatGroups: {e}")