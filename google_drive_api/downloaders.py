import os  
from googleapiclient.http import MediaIoBaseDownload  # Import Google API download utility
from config import GOOGLE_EXPORTS  # Import Google exports configuration

def sanitize_filename(name: str) -> str:
    for ch in ['/', '\\', ':', '*', '?', '"', '<', '>', '|']:  # Iterate through invalid filename characters
        name = name.replace(ch, "_")  # Replace invalid characters with underscore
    return name.strip() 

def download_binary_file(service, file_id: str, local_path: str):
    os.makedirs(os.path.dirname(local_path), exist_ok=True)  # Create directory structure if it doesn't exist
    request = service.files().get_media(fileId=file_id)  # Create download request for the file
    with open(local_path, "wb") as fh:  
        downloader = MediaIoBaseDownload(fh, request)  # Create downloader object
        done = False  # Initialize download completion flag
        while not done: 
            _status, done = downloader.next_chunk()  # Download next chunk and check if done

def export_google_file(service, file_id: str, base_name: str, mime_type: str, out_dir: str):
    export_mime, ext = GOOGLE_EXPORTS.get(mime_type, ("application/pdf", ".pdf"))  # Get export format and extension for the file type
    request = service.files().export_media(fileId=file_id, mimeType=export_mime)  # Create export request for Google Docs file
    os.makedirs(out_dir, exist_ok=True)  # Create output directory if it doesn't exist
    local_path = os.path.join(out_dir, f"{base_name}{ext}")  # Create full local file path
    with open(local_path, "wb") as fh:  
        downloader = MediaIoBaseDownload(fh, request)  # Create downloader object
        done = False  # Initialize download completion flag
        while not done:  
            _status, done = downloader.next_chunk()  # Download next chunk and check if done
    return local_path  # Return the path where file was saved

def download_file_by_id(service, file_id: str, preferred_name: str, out_dir: str, meta_provider):
    meta = meta_provider(service, file_id)  # Get file metadata using the provided function
    name = sanitize_filename(meta.get("name") or preferred_name)  # Sanitize the filename
    mime = meta["mimeType"]  # Get the MIME type of the file

    if mime == "application/vnd.google-apps.folder":  # Check if the file is a Google Drive folder
        return ""  # Return empty string for folders (recurse later if needed)

    if mime.startswith("application/vnd.google-apps."):  # Check if it's a Google Apps file (Docs, Sheets, etc.)
        return export_google_file(service, file_id, name, mime, out_dir)  # Export Google Apps file to local format

    local_path = os.path.join(out_dir, name)  # Create full local file path for regular files
    download_binary_file(service, file_id, local_path)  # Download the binary file
    return local_path 
