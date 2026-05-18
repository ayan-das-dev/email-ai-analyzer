"""
Database Manager
Handles SQLite operations for caching emails and job data
"""

import sqlite3
from typing import List, Dict, Optional
from datetime import datetime
import config


class DatabaseManager:
    def __init__(self, db_file: str = config.DATABASE_FILE):
        self.db_file = db_file
        self.init_database()

    def init_database(self):
        """Initialize database schema"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # Emails table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS emails (
                id TEXT PRIMARY KEY,
                subject TEXT,
                from_addr TEXT,
                to_addr TEXT,
                date TEXT,
                body TEXT,
                category TEXT,
                summary TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Jobs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email_id TEXT NOT NULL,
                job_title TEXT,
                company TEXT,
                salary TEXT,
                location TEXT,
                deadline TEXT,
                required_skills TEXT,
                relevance_score REAL,
                match_reasons TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(email_id) REFERENCES emails(id)
            )
        """)
        
        # Summaries cache table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS summaries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email_id TEXT NOT NULL UNIQUE,
                summary TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(email_id) REFERENCES emails(id)
            )
        """)
        
        conn.commit()
        conn.close()
        print("✓ Database initialized")

    def insert_email(self, email: Dict) -> bool:
        """Insert or update email in database"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT OR REPLACE INTO emails 
                (id, subject, from_addr, to_addr, date, body, category, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            """, (
                email.get("id"),
                email.get("subject"),
                email.get("from"),
                email.get("to"),
                email.get("date"),
                email.get("body"),
                email.get("category"),
            ))
            
            conn.commit()
            conn.close()
            return True
        
        except Exception as e:
            print(f"Error inserting email: {e}")
            return False

    def insert_summary(self, email_id: str, summary: str) -> bool:
        """Cache email summary"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT OR REPLACE INTO summaries (email_id, summary)
                VALUES (?, ?)
            """, (email_id, summary))
            
            conn.commit()
            conn.close()
            return True
        
        except Exception as e:
            print(f"Error inserting summary: {e}")
            return False

    def insert_job(self, job: Dict) -> bool:
        """Insert extracted job information"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            # Convert lists to comma-separated strings
            skills_str = ",".join(job.get("required_skills", []))
            reasons_str = "|".join(job.get("match_reasons", []))
            
            cursor.execute("""
                INSERT INTO jobs 
                (email_id, job_title, company, salary, location, deadline, required_skills, relevance_score, match_reasons)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                job.get("email_id"),
                job.get("job_title"),
                job.get("company"),
                job.get("salary"),
                job.get("location"),
                job.get("application_deadline"),
                skills_str,
                job.get("relevance_score"),
                reasons_str,
            ))
            
            conn.commit()
            conn.close()
            return True
        
        except Exception as e:
            print(f"Error inserting job: {e}")
            return False

    def get_emails_by_category(self, category: str) -> List[Dict]:
        """Get all emails in a specific category"""
        try:
            conn = sqlite3.connect(self.db_file)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT * FROM emails WHERE category = ? ORDER BY date DESC
            """, (category,))
            
            emails = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return emails
        
        except Exception as e:
            print(f"Error getting emails: {e}")
            return []

    def get_job_opportunities(self, min_relevance: float = 0.0) -> List[Dict]:
        """Get job opportunities sorted by relevance"""
        try:
            conn = sqlite3.connect(self.db_file)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT * FROM jobs 
                WHERE relevance_score >= ?
                ORDER BY relevance_score DESC, created_at DESC
            """, (min_relevance,))
            
            jobs = [dict(row) for row in cursor.fetchall()]
            
            # Convert string fields back to lists
            for job in jobs:
                job["required_skills"] = job["required_skills"].split(",") if job["required_skills"] else []
                job["match_reasons"] = job["match_reasons"].split("|") if job["match_reasons"] else []
            
            conn.close()
            return jobs
        
        except Exception as e:
            print(f"Error getting jobs: {e}")
            return []

    def get_summary(self, email_id: str) -> Optional[str]:
        """Get cached summary for email"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute("SELECT summary FROM summaries WHERE email_id = ?", (email_id,))
            result = cursor.fetchone()
            conn.close()
            
            return result[0] if result else None
        
        except Exception as e:
            print(f"Error getting summary: {e}")
            return None

    def search_emails(self, query: str) -> List[Dict]:
        """Search emails by subject or content"""
        try:
            conn = sqlite3.connect(self.db_file)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            search_term = f"%{query}%"
            cursor.execute("""
                SELECT * FROM emails 
                WHERE subject LIKE ? OR body LIKE ? OR from_addr LIKE ?
                ORDER BY date DESC
            """, (search_term, search_term, search_term))
            
            emails = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return emails
        
        except Exception as e:
            print(f"Error searching emails: {e}")
            return []

    def get_email_count(self) -> Dict[str, int]:
        """Get count of emails by category"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT category, COUNT(*) as count FROM emails GROUP BY category
            """)
            
            counts = {row[0]: row[1] for row in cursor.fetchall()}
            conn.close()
            
            return counts
        
        except Exception as e:
            print(f"Error getting email count: {e}")
            return {}

    def delete_email(self, email_id: str) -> bool:
        """Delete email and related records"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute("DELETE FROM emails WHERE id = ?", (email_id,))
            cursor.execute("DELETE FROM jobs WHERE email_id = ?", (email_id,))
            cursor.execute("DELETE FROM summaries WHERE email_id = ?", (email_id,))
            
            conn.commit()
            conn.close()
            return True
        
        except Exception as e:
            print(f"Error deleting email: {e}")
            return False
