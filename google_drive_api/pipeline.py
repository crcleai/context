import os  
from downloaders import download_file_by_id  # Import file download function

def display_files_dict(files_dict: dict):
    if not files_dict:  # Check if the dictionary is empty
        print("No files found.")  
        return  
    print("Files:")  
    for name, ids in files_dict.items():  # Iterate through each file name and its IDs
        print(f"- {name} ({ids})") 

def download_all_from_map_ids_only(service, files_map: dict, out_dir: str, meta_provider):
    os.makedirs(out_dir, exist_ok=True)  # Create output directory if it doesn't exist

    for name, ids in files_map.items():  # Iterate through each file name and its list of IDs
        multiple = len(ids) > 1  # Check if there are multiple files with the same name
        for idx, fid in enumerate(ids):  # Iterate through each file ID with its index
            display_name = name if not multiple else f"{name} ({idx+1})"  # Create display name, adding number suffix for duplicates
            saved = download_file_by_id(service, fid, display_name, out_dir, meta_provider)  # Download the file by its ID
            if saved:  
                print(f"Saved: {saved}") 
            else:  
                print(f"Skipped (folder): {display_name}")  
