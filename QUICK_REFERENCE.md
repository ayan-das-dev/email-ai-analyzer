# ⚡ Quick Reference Guide

## 📋 File Overview

| File | Purpose |
|------|---------|
| **app.py** | Main Streamlit dashboard (run this to start!) |
| **config.py** | All configuration and settings |
| **gmail_client.py** | Gmail API authentication & email fetching |
| **email_parser.py** | Email categorization and parsing |
| **ai_summarizer.py** | Openrouter API integration for summaries |
| **job_analyzer.py** | Job detection and information extraction |
| **db_manager.py** | SQLite database operations |
| **utils.py** | Helper functions and utilities |
| **requirements.txt** | Python package dependencies |
| **.env.example** | Environment variables template |
| **README.md** | Full documentation |
| **SETUP_GUIDE.md** | Step-by-step installation guide |
| **PROJECT_SUMMARY.md** | Complete project overview |

## 🚀 Getting Started

### 1️⃣ Install
```bash
pip install -r requirements.txt
```

### 2️⃣ Setup
```bash
# Copy template
copy .env.example .env

# Edit .env and add:
# OPENROUTER_API_KEY=your_key_here
# Then download credentials.json from Google Cloud Console
```

### 3️⃣ Run
```bash
streamlit run app.py
```

### 4️⃣ Authenticate
When prompted, sign in with your Gmail account and approve permissions.

## 🎯 Main Features

### 📧 Email Management
- Fetch from Gmail
- Auto-categorize (Jobs, Work, Personal, Spam)
- View summaries
- Search emails

### 🤖 AI Summaries
- Powered by Openrouter
- Instant summaries of emails
- Cached for fast access

### 🎯 Job Detection
- Auto-detect job emails
- Extract: title, company, salary, location, deadline, skills
- Relevance scoring (0-100%)
- Match reasons explained

### 📊 Dashboard
- Email statistics
- Category breakdown
- Job opportunities ranked
- Full-text search

## ⚙️ Configuration

### Update Your Profile (config.py)
```python
USER_PROFILE = {
    "current_role": "Your Current Role",
    "target_role": "Data Engineer",
    "skills": ["Python", "SQL", "ETL", "Cloud", "Analytics"],
}
```

### Change Email Categories (config.py)
```python
EMAIL_CATEGORIES = {
    "jobs": ["job", "opportunity", "career", ...],
    "work": ["meeting", "project", ...],
    "personal": ["family", "friend", ...],
}
```

### Adjust Job Keywords (config.py)
```python
JOB_KEYWORDS = {
    "high": ["data engineer", "etl engineer", ...],
    "medium": ["data", "python", ...],
}
```

### Change AI Model (.env)
```
SUMMARIZATION_MODEL=meta-llama/llama-2-70b-chat
```

## 🔑 API Keys & Credentials

### Gmail API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create project → Enable Gmail API → Create OAuth 2.0 credentials
3. Download as `credentials.json` and place in project root

### Openrouter API
1. Go to [Openrouter.ai](https://openrouter.ai)
2. Get API key from account dashboard
3. Add to `.env` file: `OPENROUTER_API_KEY=your_key`

## 🖥️ Dashboard Navigation

### 📂 Categories Tab
- View emails by type
- Click to expand and read summaries
- See job opportunities flagged in emails

### 🎯 Job Opportunities Tab
- All detected jobs ranked by relevance
- Star ratings (⭐⭐⭐ = best matches)
- Filter by relevance score slider
- View extracted job details

### 🔍 Search Tab
- Search across all cached emails
- Filter by subject, sender, or content
- View matching emails with summaries

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Credentials not found" | Download from Google Cloud Console |
| "API key not set" | Add to .env file, restart app |
| "No emails found" | Check inbox, verify Gmail API is enabled |
| "Permission denied" | Complete OAuth authentication |
| "Rate limited" | Wait or reduce batch size |

## 📊 Database Structure

### emails table
- `id` - Gmail message ID
- `subject` - Email subject
- `from_addr` - Sender email
- `body` - Email content
- `category` - Auto-categorized type
- `summary` - AI-generated summary

### jobs table
- `email_id` - Source email
- `job_title` - Job position
- `company` - Employer name
- `salary` - Salary range
- `location` - Job location
- `deadline` - Application deadline
- `required_skills` - Needed skills
- `relevance_score` - Match score (0-1)

### summaries table
- `email_id` - Email reference
- `summary` - Cached AI summary

## 💡 Pro Tips

1. **First run slower** - Caching makes it faster next time
2. **Start small** - Use 5-10 emails to test first
3. **Adjust threshold** - Lower score = more jobs found
4. **Save credentials** - Won't prompt again after first run
5. **Profile matters** - Update skills for better matching
6. **Cache helps** - Summaries are reused, not regenerated

## 📈 Performance

- **Fetch 10 emails**: ~2 seconds
- **Summarize batch**: ~30-60 seconds (first time)
- **Subsequent runs**: Much faster (cached)
- **Search**: <1 second
- **Dashboard load**: ~2 seconds

## 🎓 Code Structure

```
app.py (Main)
├── GmailClient (fetch emails)
├── EmailParser (categorize)
├── AISummarizer (summarize)
├── JobAnalyzer (detect jobs)
└── DatabaseManager (cache data)
```

## 🔄 Data Flow

```
Gmail → Fetch → Parse → Summarize → Analyze → Database → Dashboard
```

## 🛡️ Security Checklist

- ✅ Never share `.env` or `credentials.json`
- ✅ Keep API keys private
- ✅ Review app permissions in Gmail settings
- ✅ Don't commit sensitive files to git
- ✅ Use strong passwords for accounts

## 📞 Help Resources

- **Setup issues?** → Read SETUP_GUIDE.md
- **How to use?** → Read README.md
- **Project overview?** → Read PROJECT_SUMMARY.md
- **Code details?** → Check docstrings in .py files
- **Config help?** → See config.py comments

## 🚀 Quick Commands

```bash
# Start the app
streamlit run app.py

# Install dependencies
pip install -r requirements.txt

# Check Python version
python --version

# View current directory
dir

# List database tables
sqlite3 email_database.db ".schema"

# Restart the app
# Press Ctrl+C, then: streamlit run app.py
```

## 🎯 Next Steps

1. **Complete setup** from SETUP_GUIDE.md
2. **Get credentials** from Google Cloud Console
3. **Get API key** from Openrouter
4. **Run app** with `streamlit run app.py`
5. **Fetch emails** - Click "🔄 Fetch & Analyze Emails"
6. **Explore** - Check Categories, Jobs, Search tabs
7. **Customize** - Edit config.py for your profile

## 📝 Customization Ideas

- Add more email categories
- Create job blacklist (companies to avoid)
- Add salary visualization
- Build comparison tool
- Add application tracking
- Create email notifications
- Export job opportunities to CSV
- Build resume matching

## 🎉 You're Ready!

Everything is set up. Just follow the SETUP_GUIDE.md and you'll be analyzing emails in minutes!

**Happy job hunting! 🚀📧✨**

---

For detailed help:
- 📖 Full docs: README.md
- 🛠️ Setup steps: SETUP_GUIDE.md  
- 📊 Project overview: PROJECT_SUMMARY.md
