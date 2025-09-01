from auth import authenticate  # Import authentication function
from drive_api import build_service, get_drive_files_dict_multi, get_file_meta  # Import Google Drive API functions
from pipeline import display_files_dict, download_all_from_map_ids_only  # Import pipeline functions
from config import OUT_DIR  # Import output directory configuration

def main():
    creds = authenticate()  # Authenticate with Google Drive API
    service = build_service(creds)  # Build Google Drive service object

    # Your original listing (IDs-only map)
    files_dict = get_drive_files_dict_multi(service, folder_id="root", page_size=10)  # Get dictionary of files from Google Drive root folder
    display_files_dict(files_dict)  # Display the list of files found

    # Save everything under your fixed project path
    download_all_from_map_ids_only(service, files_dict, out_dir=OUT_DIR, meta_provider=get_file_meta)  # Download all files to the specified output directory

    print(f"\nDone. Files saved under {OUT_DIR}")  

if __name__ == "__main__": 
    main()
