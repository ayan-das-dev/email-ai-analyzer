# 📧 AI Email Summary & Job Opportunity Analyzer

A Python application that intelligently analyzes your Gmail emails, generates AI-powered summaries, categorizes messages, and identifies job opportunities tailored to your career goals.

## ✨ Features

- **📧 Email Integration**: Securely connect to Gmail via OAuth
- **🤖 AI Summaries**: Generate concise summaries using Openrouter API
- **📂 Smart Categorization**: Automatically organize emails (Jobs, Work, Personal, Spam)
- **🎯 Job Detection**: Identify and highlight job opportunities in your inbox
- **💼 Job Analysis**: Extract key details (title, company, salary, location, deadline, skills)
- **🔄 Relevance Scoring**: Matches opportunities to your Data Engineer profile
- **💾 Smart Caching**: Local SQLite database prevents redundant API calls
- **🔍 Search**: Full-text email search functionality
- **📊 Dashboard**: Beautiful Streamlit UI for easy navigation

## 🛠️ Tech Stack

- **Backend**: Python 3.9+
- **Frontend**: Streamlit
- **Email**: Gmail API
- **AI**: Openrouter API (with Llama 2)
- **Database**: SQLite3
- **Libraries**: google-auth, requests, pandas

## 📋 Prerequisites

- Python 3.9 or higher
- Gmail account with API access enabled
- Openrouter API key
- Internet connection

## 🚀 Installation

### 1. Clone or Download the Project

```bash
cd d:\Python\Mail_sorter
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup Gmail API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable the Gmail API
4. Create OAuth 2.0 credentials (Desktop application)
5. Download the credentials JSON file
6. Save it as `credentials.json` in the project root

### 4. Configure Environment

Create a `.env` file based on `.env.example`:

```bash
# Copy the example
copy .env.example .env
```

Edit `.env` and add:

```
GMAIL_CREDENTIALS_FILE=credentials.json
GMAIL_TOKEN_FILE=token.json
OPENROUTER_API_KEY=your_openrouter_api_key_here
EMAIL_BATCH_SIZE=10
CACHE_EMAILS=true
SUMMARIZATION_MODEL=meta-llama/llama-2-70b-chat
JOB_RELEVANCE_THRESHOLD=0.6
```

### 5. Get Openrouter API Key

1. Visit [Openrouter.ai](https://openrouter.ai)
2. Sign up and get your API key
3. Add it to your `.env` file

## 🎯 Quick Start

### Run the Dashboard

```bash
venv\Scripts\python.exe -m streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### First Time Setup

1. Click **"🔄 Fetch & Analyze Emails"** button
2. On first run, you'll be prompted to authenticate with Gmail
3. Grant permissions when asked
4. The app will fetch and analyze your emails
5. View summaries, categories, and job opportunities

## 📖 Usage Guide

### 📂 Categories Tab
- View emails organized by type (Jobs, Work, Personal, Spam)
- Click on any email to see full content and AI-generated summary
- Category metrics show distribution at a glance

### 🎯 Job Opportunities Tab
- Auto-detected job emails with relevance scoring
- Star ratings (⭐⭐⭐ = high match, ⭐ = potential match)
- Extracted job details: title, company, location, salary
- **Match Analysis**: Shows why the job fits your profile
- Filter by relevance score to focus on best matches

### 🔍 Search Tab
- Search across all cached emails
- Find emails by subject, sender, or content
- Quick access to relevant messages

## ⚙️ Customization

### Customize User Profile

Edit `config.py` to match your profile:

```python
USER_PROFILE = {
    "current_role": "Your Current Role",
    "target_role": "Data Engineer",
    "skills": ["Python", "SQL", "ETL", "Cloud", "Analytics"],
    "experience_years": "0+",
}
```

### Adjust Email Categories

Modify `EMAIL_CATEGORIES` in `config.py` to add/remove keywords:

```python
EMAIL_CATEGORIES = {
    "jobs": ["job", "opportunity", "application", ...],
    "work": ["meeting", "project", ...],
    # Add more as needed
}
```

### Change AI Model

Update `SUMMARIZATION_MODEL` in `.env`:

```
SUMMARIZATION_MODEL=meta-llama/llama-2-70b-chat
```

Available models on Openrouter: gpt-4, claude-2, llama-2, etc.

## 🔐 Security Notes

- **Never commit** `.env`, `credentials.json`, or `token.json` to version control
- Gmail credentials are stored locally and only used for your account
- API keys are read from environment variables, not hardcoded
- Emails are cached locally in SQLite database

## 📊 Database Schema

The app uses SQLite with three main tables:

### emails
- Cached email records
- Includes subject, from, to, date, body, category
- Used for fast searching and categorization

### jobs
- Extracted job opportunities
- Stores title, company, salary, location, deadline
- Links to source email via `email_id`

### summaries
- Cache for AI-generated summaries
- Prevents re-summarizing same email

## 🐛 Troubleshooting

### "Gmail credentials file not found"
- Ensure `credentials.json` exists in project root
- Download from Google Cloud Console

### "OPENROUTER_API_KEY not set"
- Check your `.env` file has the correct key
- Verify the key from openrouter.ai account

### "No emails found"
- Check your Gmail inbox has messages
- Verify Gmail API permissions are granted
- Check internet connection

### Slow summarization
- First run may be slow due to API calls
- Subsequent runs use cached summaries (much faster)
- Consider fetching fewer emails initially

## 📈 Performance Tips

1. **Use caching**: Leave `CACHE_EMAILS=true` to avoid re-processing
2. **Batch processing**: Start with 10-15 emails, increase gradually
3. **Adjust relevance threshold**: Higher threshold = fewer but more relevant jobs
4. **Periodic cleanup**: Database grows over time, consider archiving old emails

## 🤝 How It Works

```
1. Gmail API → Fetch emails from inbox
2. Email Parser → Categorize and extract text
3. AI Summarizer → Generate concise summaries via Openrouter
4. Job Analyzer → Detect jobs and extract structured data
5. Database → Cache for fast retrieval and search
6. Streamlit → Display interactive dashboard
```

## 🎯 For Data Engineer Job Search

The app is pre-configured to identify Data Engineer opportunities with:

- **Keywords**: "Data Engineer", "ETL Engineer", "Pipeline Engineer"
- **Tech Stack**: Python, SQL, ETL, cloud data tools, analytics
- **Relevance Scoring**: Matches jobs to your current skills and target role
- **Match Reasons**: Explains why each job is relevant to you

## 📝 License

This project is for personal use. Feel free to modify and extend!

## 🚀 Next Steps

- [ ] Add email reply drafting
- [ ] Implement job application tracking
- [ ] Add salary range visualization
- [ ] Create job comparison tool
- [ ] Add email scheduling notifications
- [ ] Support for multiple email accounts

## 💡 Tips for Best Results

1. **First-time setup**: Start with 10 emails to test the pipeline
2. **Gmail labels**: Create labels for "Jobs" and filter for those
3. **Regular updates**: Run weekly to catch new opportunities
4. **Profile updates**: Keep your skills list current for accurate matching
5. **Relevance threshold**: Start at 0.6, adjust based on quality

## 📞 Support

For issues or questions:
1. Check Gmail API setup in Google Cloud Console
2. Verify Openrouter API key is valid
3. Ensure all dependencies are installed: `venv\Scripts\python.exe -m pip install -r requirements.txt`
4. Check `.env` file configuration

---

**Happy job hunting! 🎉**
