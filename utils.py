"""
Utility Helper Functions
"""

import re
from typing import List, Optional
from datetime import datetime, timedelta


def parse_email_address(email_str: str) -> str:
    """
    Extract email address from 'Name <email@example.com>' format
    
    Args:
        email_str: Email string in standard format
    
    Returns:
        Clean email address
    """
    match = re.search(r'<(.+?)>', email_str)
    if match:
        return match.group(1)
    return email_str.strip()


def extract_name_from_email(email_str: str) -> str:
    """Extract sender name from email string"""
    match = re.match(r'([^<]+)<', email_str)
    if match:
        return match.group(1).strip()
    return email_str.split('@')[0] if '@' in email_str else email_str


def clean_text(text: str) -> str:
    """
    Clean email text by removing excessive whitespace and special chars
    """
    # Remove excessive whitespace
    text = " ".join(text.split())
    # Remove URLs for privacy
    text = re.sub(r'http\S+|www\S+', '[URL]', text)
    return text


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text with ellipsis"""
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text


def format_timestamp(timestamp_str: str) -> str:
    """Format email timestamp for display"""
    try:
        # Try parsing common email date formats
        from email.utils import parsedate_to_datetime
        dt = parsedate_to_datetime(timestamp_str)
        return dt.strftime("%b %d, %Y %H:%M")
    except:
        return timestamp_str


def calculate_days_ago(timestamp_str: str) -> Optional[str]:
    """Calculate how many days ago an email was sent"""
    try:
        from email.utils import parsedate_to_datetime
        email_date = parsedate_to_datetime(timestamp_str)
        days_ago = (datetime.now(email_date.tzinfo) - email_date).days
        
        if days_ago == 0:
            return "Today"
        elif days_ago == 1:
            return "Yesterday"
        elif days_ago < 7:
            return f"{days_ago} days ago"
        elif days_ago < 30:
            return f"{days_ago // 7} weeks ago"
        else:
            return f"{days_ago // 30} months ago"
    except:
        return None


def extract_keywords(text: str, keywords: List[str]) -> List[str]:
    """Extract matching keywords from text"""
    text_lower = text.lower()
    found_keywords = []
    
    for keyword in keywords:
        if keyword.lower() in text_lower:
            found_keywords.append(keyword)
    
    return list(set(found_keywords))


def estimate_read_time(text: str, wpm: int = 200) -> int:
    """
    Estimate reading time in minutes
    
    Args:
        text: Content to read
        wpm: Words per minute (default 200)
    
    Returns:
        Estimated minutes to read
    """
    word_count = len(text.split())
    return max(1, word_count // wpm)


def calculate_relevance_score(text: str, keywords: dict) -> float:
    """
    Calculate relevance score based on keyword presence
    
    Args:
        text: Text to score
        keywords: Dict with priority weights
    
    Returns:
        Score between 0 and 1
    """
    text_lower = text.lower()
    score = 0.0
    
    for priority, words in keywords.items():
        weight = {"high": 0.4, "medium": 0.2, "low": 0.1}.get(priority, 0)
        
        for word in words:
            if word.lower() in text_lower:
                score += weight
    
    return min(score, 1.0)


def safe_get(dict_obj: dict, key: str, default: str = "N/A") -> str:
    """Safely get dictionary value with default"""
    value = dict_obj.get(key)
    return value if value else default


def chunk_list(lst: list, chunk_size: int) -> list:
    """Split list into chunks"""
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]
