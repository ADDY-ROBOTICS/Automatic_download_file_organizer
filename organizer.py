"""
File Organizer - Automatically organizes files in a directory by type
"""

import os
import shutil
from pathlib import Path
from file_categories import FILE_CATEGORIES

def confirm_organization(downloads_path):
    """
    Ask user for confirmation before organizing files
    """
    print(f"\nWARNING: You are about to organize: {downloads_path}")
    print("This will move ALL files into category folders.")
    response = input("Do you want to continue? (y/n): ")
    return response.lower() in ['y', 'yes']

def create_category_folders(destination_path, categories):
    """
    Create all category folders in the destination directory
    Ensures 'Other' folder exists even if not in categories
    """
    print("\nCreating category folders...")
    
    all_categories = list(categories.keys())
    if "Other" not in all_categories:
        all_categories.append("Other")
    
    for category in all_categories:
        folder_path = destination_path / category
        if not folder_path.exists():
            folder_path.mkdir()
            print(f"  Created: {category}")

def get_file_category(file_path):
    """
    Determine file category based on file extension
    Returns 'Folders' for directories, 'Other' for unknown files
    """
    if file_path.is_dir():
        return "Folders"
    
    extension = file_path.suffix.lower()
    
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    
    return "Other"

def move_file_to_category(file_path, category, destination_path):
    """
    Move file to appropriate category folder
    Handles duplicate names by adding counter
    Returns True if successful, False if failed
    """
    if file_path.is_dir():
        print(f"  Skipping folder: {file_path.name}")
        return False
    
    category_folder = destination_path / category
    destination_file = category_folder / file_path.name
    
    counter = 1
    original_destination = destination_file
    while destination_file.exists():
        stem = original_destination.stem
        suffix = original_destination.suffix
        destination_file = category_folder / f"{stem}_{counter}{suffix}"
        counter += 1
    
    try:
        shutil.move(str(file_path), str(destination_file))
        if destination_file != original_destination:
            print(f"  Moved: {file_path.name} -> {category}/{destination_file.name} (renamed)")
        else:
            print(f"  Moved: {file_path.name} -> {category}/")
        return True
    except Exception as e:
        print(f"  Error moving {file_path.name}: {e}")
        return False

def organize_downloads_folder(downloads_path=None):
    """
    Main function to organize files in specified directory
    Handles file categorization, folder creation, and file moving
    """
    if downloads_path is None:
        downloads_path = Path.home() / "Downloads"
    else:
        downloads_path = Path(downloads_path)
    
    print(f"Organizing: {downloads_path}")
    
    if not downloads_path.exists():
        print(f"Error: The folder {downloads_path} does not exist!")
        return []
    
    items = list(downloads_path.iterdir())
    print(f"Found {len(items)} items to organize")
    
    create_category_folders(downloads_path, FILE_CATEGORIES)
    
    print("\nOrganizing files...")
    moved_count = 0
    skipped_count = 0
    
    for item in items:
        if item.is_file():
            category = get_file_category(item)
            success = move_file_to_category(item, category, downloads_path)
            if success:
                moved_count += 1
            else:
                skipped_count += 1
        else:
            print(f"  Skipping folder: {item.name}")
            skipped_count += 1
    
    print(f"\nOrganization complete!")
    print(f"Files moved: {moved_count}")
    print(f"Items skipped: {skipped_count}")
    
    return items

if __name__ == "__main__":
    target_folder = "C:\\DOWNLOADS"
    
    if confirm_organization(target_folder):
        items = organize_downloads_folder(target_folder)
        print("\nOrganization completed successfully!")
    else:
        print("Organization cancelled.")