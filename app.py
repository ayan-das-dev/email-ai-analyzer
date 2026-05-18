"""
Streamlit Dashboard
Main user interface for Email AI Summary & Job Opportunity Analyzer
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import config
from gmail_client import GmailClient
from email_parser import EmailParser
from ai_summarizer import AISummarizer
from job_analyzer import JobAnalyzer
from db_manager import DatabaseManager


def init_session_state():
    """Initialize Streamlit session state"""
    if "emails" not in st.session_state:
        st.session_state.emails = []
    if "jobs" not in st.session_state:
        st.session_state.jobs = []
    if "db" not in st.session_state:
        st.session_state.db = DatabaseManager()
    if "parser" not in st.session_state:
        st.session_state.parser = EmailParser()
    if "job_analyzer" not in st.session_state:
        st.session_state.job_analyzer = JobAnalyzer()


def fetch_and_process_emails(num_emails=10):
    """Fetch emails from Gmail and process them"""
    with st.spinner("📧 Fetching emails from Gmail..."):
        try:
            gmail_client = GmailClient()
            raw_emails = gmail_client.get_emails(max_results=num_emails)
            
            if not raw_emails:
                st.warning("No emails found")
                return
            
            # Parse and categorize emails
            st.session_state.emails = []
            summarizer = AISummarizer()
            
            for raw_email in raw_emails:
                parsed_email = st.session_state.parser.parse_email(raw_email)
                
                # Cache in database
                st.session_state.db.insert_email(parsed_email)
                
                # Generate summary
                summary = st.session_state.db.get_summary(parsed_email["id"])
                if not summary:
                    summary = summarizer.summarize_email(parsed_email)
                    st.session_state.db.insert_summary(parsed_email["id"], summary)
                
                parsed_email["summary"] = summary
                
                # Analyze for job opportunities
                if st.session_state.job_analyzer.is_job_email(parsed_email):
                    job_details = st.session_state.job_analyzer.extract_job_details(parsed_email)
                    if job_details:
                        st.session_state.db.insert_job(job_details)
                        parsed_email["job_details"] = job_details
                
                st.session_state.emails.append(parsed_email)
            
            st.session_state.jobs = st.session_state.db.get_job_opportunities(
                min_relevance=config.JOB_RELEVANCE_THRESHOLD
            )
            
            st.success(f"✓ Processed {len(st.session_state.emails)} emails")
        
        except Exception as e:
            st.error(f"Error: {str(e)}")


def display_email_categories():
    """Display emails organized by category"""
    st.subheader("📂 Emails by Category")
    
    # Get counts
    counts = st.session_state.db.get_email_count()
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Jobs", counts.get("jobs", 0), delta="🎯")
    with col2:
        st.metric("Work", counts.get("work", 0), delta="💼")
    with col3:
        st.metric("Personal", counts.get("personal", 0), delta="👥")
    with col4:
        st.metric("Spam", counts.get("spam", 0), delta="🚫")
    with col5:
        st.metric("Other", counts.get("other", 0), delta="❓")
    
    # Category selector
    selected_category = st.selectbox(
        "View emails from category:",
        ["all", "jobs", "work", "personal", "spam", "other"]
    )
    
    if selected_category == "all":
        emails = st.session_state.emails
    else:
        emails = [e for e in st.session_state.emails if e.get("category") == selected_category]
    
    if emails:
        for email in emails:
            with st.expander(f"📧 {email['subject'][:50]}... from {email['from'][:30]}"):
                st.write(f"**From:** {email['from']}")
                st.write(f"**Date:** {email['date']}")
                st.write(f"**Category:** {email['category']}")
                
                st.write("**Summary:**")
                st.info(email.get("summary", "No summary available"))
                
                show_body = st.checkbox(
                    "View full content",
                    key=f"show_body_{email['id']}",
                )
                if show_body:
                    st.text(email["body"][:1000])
                
                if email.get("job_details"):
                    st.write("**🎯 Job Opportunity Detected!**")
                    job = email["job_details"]
                    st.write(f"- **Title:** {job.get('job_title', 'N/A')}")
                    st.write(f"- **Company:** {job.get('company', 'N/A')}")
                    st.write(f"- **Location:** {job.get('location', 'N/A')}")
                    st.write(f"- **Salary:** {job.get('salary', 'N/A')}")


def display_job_opportunities():
    """Display identified job opportunities"""
    st.subheader("🎯 Job Opportunities")
    
    if not st.session_state.jobs:
        st.info("No job opportunities found. Try fetching more emails.")
        return
    
    # Filter by relevance
    min_relevance = st.slider("Minimum Relevance Score", 0.0, 1.0, config.JOB_RELEVANCE_THRESHOLD)
    
    filtered_jobs = [j for j in st.session_state.jobs if j.get("relevance_score", 0) >= min_relevance]
    
    st.write(f"Found **{len(filtered_jobs)}** matching opportunities")
    
    for job in filtered_jobs:
        # Color code by relevance score
        if job["relevance_score"] >= 0.8:
            emoji = "⭐⭐⭐"
            color = "green"
        elif job["relevance_score"] >= 0.6:
            emoji = "⭐⭐"
            color = "orange"
        else:
            emoji = "⭐"
            color = "blue"
        
        with st.expander(
            f"{emoji} {job.get('job_title', 'N/A')} at {job.get('company', 'N/A')} "
            f"(Relevance: {job.get('relevance_score', 0):.0%})"
        ):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Job Details**")
                st.write(f"- **Title:** {job.get('job_title', 'N/A')}")
                st.write(f"- **Company:** {job.get('company', 'N/A')}")
                st.write(f"- **Location:** {job.get('location', 'N/A')}")
                st.write(f"- **Salary:** {job.get('salary', 'N/A')}")
                st.write(f"- **Deadline:** {job.get('deadline', 'N/A')}")
            
            with col2:
                st.write("**Match Analysis**")
                st.write(f"- **Relevance Score:** {job.get('relevance_score', 0):.0%}")
                
                if job.get("match_reasons"):
                    st.write("**Why this matches your profile:**")
                    for reason in job.get("match_reasons", []):
                        st.write(reason)
            
            if job.get("required_skills"):
                st.write("**Required Skills:**")
                skills = job.get("required_skills", [])
                st.write(", ".join([s for s in skills if s]))


def display_email_search():
    """Email search interface"""
    st.subheader("🔍 Search Emails")
    
    search_query = st.text_input("Search by subject, sender, or content:")
    
    if search_query:
        results = st.session_state.db.search_emails(search_query)
        
        st.write(f"Found **{len(results)}** matching emails")
        
        for email in results:
            with st.expander(f"📧 {email.get('subject', 'No subject')[:50]}..."):
                st.write(f"**From:** {email.get('from_addr')}")
                st.write(f"**Date:** {email.get('date')}")
                st.write(f"**Summary:** {email.get('summary', 'N/A')}")


def main():
    """Main Streamlit app"""
    st.set_page_config(
        page_title="Email AI Analyzer",
        page_icon="📧",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    init_session_state()
    
    # Header
    st.title("📧 AI Email Summary & Job Opportunity Analyzer")
    st.write("Smart email categorization, AI summaries, and job opportunity detection")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Controls")
        
        st.write(f"**👤 Profile:** {config.USER_PROFILE['current_role']}")
        st.write(f"**🎯 Target:** {config.USER_PROFILE['target_role']}")
        st.write(f"**💡 Skills:** {', '.join(config.USER_PROFILE['skills'][:3])}...")
        
        st.divider()
        
        num_emails = st.slider("Number of emails to fetch", 5, 50, 10)
        
        if st.button("🔄 Fetch & Analyze Emails", use_container_width=True):
            fetch_and_process_emails(num_emails)
        
        st.divider()
        
        page = st.radio(
            "Navigation",
            ["📂 Categories", "🎯 Job Opportunities", "🔍 Search"],
            label_visibility="collapsed"
        )
    
    # Main content
    if page == "📂 Categories":
        display_email_categories()
    
    elif page == "🎯 Job Opportunities":
        display_job_opportunities()
    
    elif page == "🔍 Search":
        display_email_search()
    
    # Footer
    st.divider()
    st.caption("💬 Powered by Openrouter AI | Gmail API | Streamlit")


if __name__ == "__main__":
    main()
