# 🚀 Setup & Installation Guide

Complete step-by-step guide to get the Email AI Analyzer running.

## Prerequisites Checklist

- [ ] Python 3.9+ installed
- [ ] Gmail account
- [ ] Google Cloud Console access
- [ ] Openrouter.ai account

## Step 1: Install Python & Dependencies

### Check Python Installation

```bash
python --version
```

Should show Python 3.9 or higher.

### Install Required Libraries

```bash
cd d:\Python\Mail_sorter

pip install -r requirements.txt
```

This will install:
- streamlit (Dashboard UI)
- google-auth-oauthlib (Gmail API auth)
- google-api-python-client (Gmail API)
- python-dotenv (Environment variables)
- requests (HTTP client for Openrouter)

## Step 2: Setup Gmail API Access

### 2.1 Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a Project" → "NEW PROJECT"
3. Name: `Email-Analyzer` → Create
4. Wait for project to be created

### 2.2 Enable Gmail API

1. In Google Cloud Console, search for "Gmail API"
2. Click on "Gmail API"
3. Click the "ENABLE" button
4. Wait for the API to be enabled

### 2.3 Create OAuth 2.0 Credentials

1. Click "Create Credentials" button
2. Choose "OAuth 2.0 Client IDs"
3. If prompted, first create an OAuth consent screen:
   - Choose "External" for User Type
   - Fill in required fields (App name, User support email)
   - For scopes, add `https://www.googleapis.com/auth/gmail.readonly`
   - Add yourself as a test user
   - Save
4. Back to "Create Credentials":
   - Application Type: "Desktop application"
   - Name: `Email-Analyzer`
   - Create

### 2.4 Download Credentials

1. Click the download icon next to your created credential
2. Save as `credentials.json` in your project root directory:

```
d:\Python\Mail_sorter\credentials.json
```

**⚠️ Important:** Never share or commit this file!

## Step 3: Setup Openrouter API

### 3.1 Create Openrouter Account

1. Visit [Openrouter.ai](https://openrouter.ai)
2. Sign up with email or Google account
3. Verify your email

### 3.2 Get API Key

1. Go to your account dashboard
2. Click "API Keys"
3. Create a new API key
4. Copy the key (you'll see it only once!)

### 3.3 Configure Environment

1. In your project root, copy the template:

```bash
copy .env.example .env
```

2. Open `.env` and add your Openrouter API key:

```
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

3. Save the file

**⚠️ Important:** Never commit `.env` to git!

## Step 4: Project Configuration

### Edit config.py (Optional)

Customize the app for your profile:

```python
# Update your profile
USER_PROFILE = {
    "current_role": "Your Current Role",
    "target_role": "Data Engineer",
    "skills": ["Python", "SQL", "ETL", "Cloud", "Analytics"],
}

# Add job keywords relevant to you
JOB_KEYWORDS = {
    "high": ["data engineer", "etl engineer", ...],
    "medium": ["data", "analyst", ...],
}
```

## Step 5: First Run

### Start the Dashboard

```bash
streamlit run app.py
```

Expected output:
```
Collecting usage statistics. To deactivate, set browser.gatherUsageStats to False.
  You can now view your Streamlit app in your browser.
  
  URL: http://localhost:8501
```

Your browser will open automatically. If not, go to `http://localhost:8501`

### Authenticate with Gmail

1. Click "🔄 Fetch & Analyze Emails" button
2. A new browser tab will open asking to sign in with Google
3. Select your Gmail account
4. Click "Allow" to grant permissions
5. You'll see a confirmation message
6. Return to the Streamlit app

The app will fetch your emails and display them!

## Troubleshooting

### Issue: "credentials.json not found"
**Solution:** 
- Ensure you downloaded the credentials file from Google Cloud Console
- Place it in the project root directory
- Exact filename must be `credentials.json`

### Issue: "OPENROUTER_API_KEY not set"
**Solution:**
- Create or edit `.env` file
- Add your API key: `OPENROUTER_API_KEY=your_key_here`
- Save the file
- Restart the app

### Issue: "Gmail API not enabled"
**Solution:**
- Go to Google Cloud Console
- Search for "Gmail API"
- Click "ENABLE"
- Wait a moment and restart the app

### Issue: "Permission denied" on first run
**Solution:**
- Click the "🔄 Fetch & Analyze Emails" button again
- Complete the OAuth flow
- Make sure to click "Allow" on all permission screens

### Issue: Streamlit won't start
**Solution:**
```bash
# Upgrade streamlit
pip install --upgrade streamlit

# Try again
streamlit run app.py
```

### Issue: No emails are being fetched
**Solution:**
- Check your Gmail inbox has emails
- Verify Gmail API is enabled in Google Cloud Console
- Try with a smaller batch (5-10 emails)
- Check internet connection

## Project Structure

```
Mail_sorter/
├── app.py                 # Main Streamlit dashboard
├── config.py              # Configuration settings
├── gmail_client.py        # Gmail API integration
├── email_parser.py        # Email categorization
├── ai_summarizer.py       # AI summarization logic
├── job_analyzer.py        # Job opportunity detection
├── db_manager.py          # Database operations
├── utils.py               # Helper functions
├── requirements.txt       # Python dependencies
├── .env.example           # Environment template
├── .env                   # Your config (create from example)
├── credentials.json       # Gmail API credentials (from Google Cloud)
├── token.json             # Gmail token (auto-generated)
├── email_database.db      # SQLite database (auto-generated)
├── README.md              # Main documentation
└── SETUP_GUIDE.md         # This file
```

## Quick Command Reference

```bash
# Start the app
streamlit run app.py

# Install dependencies
pip install -r requirements.txt

# Upgrade packages
pip install --upgrade -r requirements.txt

# Check Python version
python --version

# List installed packages
pip list
```

## Next Steps

1. ✅ Complete setup above
2. 📧 Authenticate with Gmail
3. 🔄 Fetch some emails (start with 5-10)
4. 📂 Explore the Categories view
5. 🎯 Check Job Opportunities tab
6. 🔍 Try searching for emails
7. ⚙️ Customize config.py for your profile

## Performance Tips

- **First run:** Slower due to API calls
- **Subsequent runs:** Much faster (uses cached summaries)
- **Batch size:** Start with 10-15, increase as needed
- **Database:** Grows over time, but queries remain fast

## Security Best Practices

✅ Do:
- Keep `.env` and `credentials.json` private
- Use strong passwords for Gmail and Openrouter
- Review app permissions in Gmail settings
- Run on trusted networks

❌ Don't:
- Share `.env` or `credentials.json` files
- Commit them to git
- Post credentials in forums or issues
- Use weak API keys

## Getting Help

If you encounter issues:

1. **Check the README.md** for detailed documentation
2. **Review error messages** - they often tell you exactly what's wrong
3. **Verify API credentials** are correct
4. **Check internet connection** for API calls
5. **Restart the app** and try again

---

**You're all set! 🎉 Enjoy analyzing your emails!**

For questions or improvements, feel free to modify the code to suit your needs.
