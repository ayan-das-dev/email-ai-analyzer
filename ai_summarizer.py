"""
AI Summarizer
Generates email summaries using Openrouter API
"""

import requests
from typing import Dict, Optional
import config


class AISummarizer:
    def __init__(self):
        if not config.OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY not set in environment")
        
        self.api_key = config.OPENROUTER_API_KEY
        self.api_url = config.OPENROUTER_API_URL
        self.models = config.AVAILABLE_MODELS  # Fallback list
        self.primary_model = config.SUMMARIZATION_MODEL
        self.current_model = self.primary_model

    def summarize_email(self, email: Dict) -> Optional[str]:
        """
        Generate AI summary of email content with model fallback
        
        Args:
            email: Email dictionary with subject and body
        
        Returns:
            Summary text or None if error
        """
        if not email.get("body"):
            return "No content to summarize"
        
        prompt = self._create_prompt(email)
        
        # Try each model in fallback list
        for model in self.models:
            try:
                response = requests.post(
                    self.api_url,
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": model,
                        "messages": [
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        "temperature": 0.7,
                        "max_tokens": 150,
                    },
                    timeout=30
                )
                
                response.raise_for_status()
                result = response.json()
                self.current_model = model
                
                return result["choices"][0]["message"]["content"].strip()
            
            except requests.exceptions.RequestException as e:
                print(f"Model '{model}' failed: {str(e)}")
                continue  # Try next model
        
        # All models failed
        return f"Error: Could not summarize with any available model"

    def _create_prompt(self, email: Dict) -> str:
        """Create summarization prompt"""
        subject = email.get("subject", "")
        body = email.get("body", "")[:1000]  # Limit body size
        
        return f"""Summarize the following email in 2-3 sentences. Be concise and highlight key information.

Subject: {subject}

Body:
{body}

Summary:"""

    def batch_summarize(self, emails: list) -> Dict[str, str]:
        """
        Summarize multiple emails
        
        Returns:
            Dictionary mapping email_id to summary
        """
        summaries = {}
        
        for email in emails:
            email_id = email.get("id")
            summary = self.summarize_email(email)
            summaries[email_id] = summary
        
        return summaries
