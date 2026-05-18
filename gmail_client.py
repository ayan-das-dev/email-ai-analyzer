"""
Gmail Email Client
Handles authentication and email fetching from Gmail API
"""

import pickle
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient import discovery
from email.mime.text import MIMEText
import base64
import config


class GmailClient:
    def __init__(self):
        self.service = None
        self.authenticate()

    def authenticate(self):
        """Authenticate with Gmail API using OAuth2"""
        creds = None
        
        # Load existing token
        if os.path.exists(config.GMAIL_TOKEN_FILE):
            creds = Credentials.from_authorized_user_file(
                config.GMAIL_TOKEN_FILE, config.GMAIL_SCOPES
            )
        
        # If no valid credentials, create new ones
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(config.GMAIL_CREDENTIALS_FILE):
                    raise FileNotFoundError(
                        f"Gmail credentials file not found: {config.GMAIL_CREDENTIALS_FILE}\n"
                        "Download from: https://developers.google.com/gmail/api/quickstart/python"
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    config.GMAIL_CREDENTIALS_FILE, config.GMAIL_SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save token for future use
            with open(config.GMAIL_TOKEN_FILE, "w") as token:
                token.write(creds.to_json())
        
        self.service = discovery.build("gmail", "v1", credentials=creds)
        print("✓ Gmail authentication successful")

    def get_emails(self, max_results=10, query=""):
        """
        Fetch emails from Gmail inbox
        
        Args:
            max_results: Number of emails to fetch
            query: Gmail search query (e.g., "is:unread")
        
        Returns:
            List of email dictionaries with headers and body
        """
        try:
            results = self.service.users().messages().list(
                userId="me", q=query, maxResults=max_results
            ).execute()
            
            messages = results.get("messages", [])
            emails = []
            
            for message in messages:
                email_data = self.get_message_details(message["id"])
                emails.append(email_data)
            
            return emails
        
        except Exception as e:
            print(f"Error fetching emails: {e}")
            return []

    def get_message_details(self, message_id):
        """Get full message details"""
        try:
            message = self.service.users().messages().get(
                userId="me", id=message_id, format="full"
            ).execute()
            
            headers = message["payload"]["headers"]
            
            email_data = {
                "id": message_id,
                "subject": self._get_header(headers, "Subject"),
                "from": self._get_header(headers, "From"),
                "to": self._get_header(headers, "To"),
                "date": self._get_header(headers, "Date"),
                "body": self._get_body(message["payload"]),
            }
            
            return email_data
        
        except Exception as e:
            print(f"Error getting message details: {e}")
            return None

    def _get_header(self, headers, name):
        """Extract header value from headers list"""
        for header in headers:
            if header["name"] == name:
                return header["value"]
        return ""

    def _get_body(self, payload):
        """Extract body from email payload"""
        try:
            if "parts" in payload:
                parts = payload["parts"]
                for part in parts:
                    if part["mimeType"] == "text/plain":
                        if "data" in part["body"]:
                            return base64.urlsafe_b64decode(
                                part["body"]["data"]
                            ).decode("utf-8")
            else:
                if "data" in payload["body"]:
                    return base64.urlsafe_b64decode(
                        payload["body"]["data"]
                    ).decode("utf-8")
        except Exception as e:
            print(f"Error extracting body: {e}")
        
        return ""
