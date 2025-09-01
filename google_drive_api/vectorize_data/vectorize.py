import fitz
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

BASE_FOLDER_PATH = os.getenv("BASE_FOLDER_PATH")  # Define the base folder path

def extract_pdf_text(file_path):
    text = ""
    doc = fitz.open(file_path)  # Open the PDF file
    for page in doc:  # Iterate through each page in the PDF
        text += page.get_text()  # Extract text from the page
    return text

def get_file_paths():
    google_drive_file_paths = [] # Create empty array to store file paths for all files within the directory
    for file_name in os.listdir(BASE_FOLDER_PATH): # Iterate through all files in the base folder
        if file_name.endswith(".pdf"):
            file_path = os.path.join(BASE_FOLDER_PATH, file_name) # Create full file path using base folder path
            google_drive_file_paths.append(file_path) # Append the file path to the array
    return google_drive_file_paths # Return the array of file paths

google_drive_files_paths = get_file_paths()

for file_path in google_drive_files_paths: # Iterate through each file path in the array
    print(f"Extracting text from: {file_path}")
    text = extract_pdf_text(file_path) # Extract text from the PDF file usinf the extract_pdf_text method
    print(text + "\t")

# Vectorization using Hugginface embedding models(roberta-base model) will be implemented below or in another file based on maintainability 