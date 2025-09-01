# drive_api.py
from collections import defaultdict  # Import defaultdict for creating dictionaries with default values
from googleapiclient.discovery import build  # Import Google API service builder

def build_service(creds):
    return build("drive", "v3", credentials=creds)  # Build and return Google Drive API service object

def get_drive_files_dict_multi(service, folder_id="root", page_size=10):
    results = (
        service.files()  # Access the files collection
        .list(  # List files in the specified folder
            q=f"'{folder_id}' in parents and trashed=false",  # Query for files in the folder that aren't trashed
            pageSize=page_size,  # Set the number of files to retrieve per page
            fields="files(id, name)",  # Specify which fields to return
            orderBy="modifiedTime desc",  # Order by modification time, newest first
        )
        .execute()  # Execute the API request
    )
    files = results.get("files", [])  # Get the list of files from the results
    files_dict = defaultdict(list)  # Create a dictionary with default empty list values
    for file in files:  
        files_dict[file["name"]].append(file["id"])  # Add file ID to the list for this filename
    return files_dict  

def get_file_meta(service, file_id: str) -> dict:
    return service.files().get(fileId=file_id, fields="id,name,mimeType").execute()  # Get file metadata (ID, name, and MIME type)
