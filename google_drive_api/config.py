SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]  # Define Google Drive API scopes for read-only access

# Where files land (absolute path per your request)
OUT_DIR = r"C:\Users\om4la\Education\CrcleProject\to_vectorize"  # Define the output directory path for downloaded files

# OAuth client file (Desktop/Installed client)
CLIENT_SECRETS_FILE = "google_drive_api\credentials.json"  # Define the path to OAuth client secrets file

# Google-native → export targets (good defaults for later vectorization)
GOOGLE_EXPORTS = {
    "application/vnd.google-apps.document": (  # Google Docs files
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document", ".docx"  # Export as Word document
    ),
    "application/vnd.google-apps.spreadsheet": (  # Google Sheets files
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", ".xlsx"  # Export as Excel spreadsheet
    ),
    "application/vnd.google-apps.presentation": (  # Google Slides files
        "application/vnd.openxmlformats-officedocument.presentationml.presentation", ".pptx"  # Export as PowerPoint presentation
    ),
    "application/vnd.google-apps.drawing": ("image/png", ".png"),  # Google Drawings export as PNG image
}
