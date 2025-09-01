# auth.py
import os 
from google.auth.transport.requests import Request  # Import Google auth request handler
from google.oauth2.credentials import Credentials  # Import Google OAuth credentials class
from google_auth_oauthlib.flow import InstalledAppFlow  # Import OAuth flow for installed applications
from config import SCOPES, CLIENT_SECRETS_FILE  # Import configuration constants

def authenticate():
    creds = None  # Initialize credentials variable
    if os.path.exists("token.json"):  # Check if token file exists
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)  # Load credentials from token file

    needs_reauth = (
        not creds or not creds.valid or  # Check if credentials are missing or invalid
        (set(SCOPES) - set(getattr(creds, "scopes", []) or []))  # Check if scopes are missing
    )

    if needs_reauth:  
        if creds and creds.expired and creds.refresh_token and not (set(SCOPES) - set(creds.scopes or [])):  # Check if refresh is possible
            creds.refresh(Request())  # Refresh the expired credentials
        else:  # If refresh is not possible, do full OAuth flow
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRETS_FILE, SCOPES)  # Create OAuth flow
            creds = flow.run_local_server(port=0)  # Run OAuth flow with local server
        with open("token.json", "w") as f:  
            f.write(creds.to_json())  
    return creds  
