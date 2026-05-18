"""
Email Parser
Categorizes emails and extracts relevant information
"""

import re
from typing import Dict, List
import config


class EmailParser:
    def __init__(self):
        self.categories = config.EMAIL_CATEGORIES

    def categorize_email(self, email: Dict) -> str:
        """
        Categorize email based on subject and content
        
        Returns:
            Category name (jobs, work, personal, spam, other)
        """
        subject = email.get("subject", "").lower()
        body = email.get("body", "").lower()
        from_addr = email.get("from", "").lower()
        
        text = f"{subject} {body} {from_addr}"
        
        # Check each category
        for category, keywords in self.categories.items():
            for keyword in keywords:
                if keyword.lower() in text:
                    return category
        
        return "other"

    def parse_email(self, email: Dict) -> Dict:
        """
        Parse and enrich email data
        
        Returns:
            Enriched email dictionary with category and cleaned data
        """
        return {
            "id": email.get("id"),
            "subject": email.get("subject", "").strip(),
            "from": self._clean_email_address(email.get("from", "")),
            "to": email.get("to", "").strip(),
            "date": email.get("date", "").strip(),
            "body": self._clean_body(email.get("body", "")),
            "category": self.categorize_email(email),
        }

    def _clean_email_address(self, email_str: str) -> str:
        """Extract email address from 'Name <email@example.com>' format"""
        match = re.search(r'<(.+?)>', email_str)
        if match:
            return match.group(1)
        return email_str.strip()

    def _clean_body(self, body: str) -> str:
        """Clean email body text"""
        # Remove excessive whitespace
        body = " ".join(body.split())
        # Remove URLs for privacy
        body = re.sub(r'http\S+', '[URL]', body)
        return body

    def extract_job_keywords(self, email: Dict) -> List[str]:
        """Extract job-related keywords from email"""
        text = f"{email.get('subject', '')} {email.get('body', '')}".lower()
        keywords = []
        
        for priority, words in config.JOB_KEYWORDS.items():
            for word in words:
                if word.lower() in text:
                    keywords.append(word)
        
        return list(set(keywords))

    def get_email_snippet(self, email: Dict, max_length: int = 200) -> str:
        """Get first N characters of email body as snippet"""
        body = email.get("body", "")
        if len(body) > max_length:
            return body[:max_length] + "..."
        return body
