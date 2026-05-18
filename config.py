# Configuration Settings
import os
from dotenv import load_dotenv

load_dotenv()

# Gmail API
GMAIL_CREDENTIALS_FILE = os.getenv("GMAIL_CREDENTIALS_FILE", "credentials.json")
GMAIL_TOKEN_FILE = os.getenv("GMAIL_TOKEN_FILE", "token.json")
GMAIL_SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

# Openrouter API
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Model fallback list - tries each in order until one works
AVAILABLE_MODELS = [
    "openai/gpt-4o-mini",           # Fast & cheap (try first)
    "anthropic/claude-3.5-sonnet",  # High quality
    "openai/gpt-4o",                # More powerful
    "openai/gpt-5.2",               # Latest (if available)
]

# Primary summarization model (can be overridden in .env)
SUMMARIZATION_MODEL = os.getenv("SUMMARIZATION_MODEL", AVAILABLE_MODELS[0])

# App Settings
EMAIL_BATCH_SIZE = int(os.getenv("EMAIL_BATCH_SIZE", "10"))
CACHE_EMAILS = os.getenv("CACHE_EMAILS", "true").lower() == "true"
JOB_RELEVANCE_THRESHOLD = float(os.getenv("JOB_RELEVANCE_THRESHOLD", "0.6"))

# Database
DATABASE_FILE = "email_database.db"

# User Profile (for job matching)
USER_PROFILE = {
    "current_role": "Your Current Role",
    "target_role": "Data Engineer",
    "skills": ["Python", "SQL", "ETL", "Cloud", "Analytics"],
    "experience_years": "0+",
}

# Email Categories
EMAIL_CATEGORIES = {
    "jobs": ["job", "opportunity", "application", "career", "hire", "recruiting", "interview"],
    "work": ["meeting", "project", "deadline", "task", "urgent", "report"],
    "personal": ["family", "friend", "personal", "reminder"],
    "spam": ["unsubscribe", "promotional", "offer", "deal", "limited time"],
}

# Job Keywords (for relevance scoring)
JOB_KEYWORDS = {
    "high": ["data engineer", "etl engineer", "pipeline engineer", "snowflake", "dbt"],
    "medium": ["data", "analyst", "developer", "python", "sql", "spark", "hadoop"],
    "low": ["backend", "full stack", "devops", "cloud"],
}
