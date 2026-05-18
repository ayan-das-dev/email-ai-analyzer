"""
Job Analyzer
Detects job opportunities and extracts key information
"""

import re
from typing import Dict, List, Optional
import config


class JobAnalyzer:
    def __init__(self):
        self.relevance_threshold = config.JOB_RELEVANCE_THRESHOLD
        self.user_skills = set(s.lower() for s in config.USER_PROFILE["skills"])
        self.target_keywords = {
            "data engineer": ["data engineer", "etl engineer", "pipeline engineer"],
            "companies": ["google", "amazon", "microsoft", "uber", "airbnb", "netflix"],
            "required_skills": ["python", "sql", "snowflake", "dbt", "spark", "airflow"],
        }

    def is_job_email(self, email: Dict) -> bool:
        """Detect if email is job-related"""
        text = f"{email.get('subject', '')} {email.get('body', '')}".lower()
        
        job_indicators = [
            "job", "opportunity", "position", "role", "hire", "apply",
            "interview", "candidate", "career", "recruiting", "recruitment"
        ]
        
        count = sum(1 for indicator in job_indicators if indicator in text)
        return count >= 1

    def calculate_relevance_score(self, email: Dict) -> float:
        """
        Calculate how relevant this job is to user's profile (0-1)
        """
        text = f"{email.get('subject', '')} {email.get('body', '')}".lower()
        score = 0.0
        max_score = 0.0
        
        # Title match (highest weight)
        for title in self.target_keywords["data engineer"]:
            if title in text:
                score += 0.4
                max_score += 0.4
                break
        max_score += 0.4
        
        # Skills match
        for skill in self.user_skills:
            if skill in text:
                score += 0.1
            max_score += 0.1
        
        # Required keywords
        for keyword in self.target_keywords["required_skills"]:
            if keyword in text:
                score += 0.05
        max_score += 0.25
        
        return min(score / max_score, 1.0) if max_score > 0 else 0.0

    def extract_job_details(self, email: Dict) -> Optional[Dict]:
        """
        Extract structured job information from email
        
        Returns:
            Dictionary with job details or None if not a job email
        """
        if not self.is_job_email(email):
            return None
        
        text = f"{email.get('subject', '')} {email.get('body', '')}"
        
        details = {
            "email_id": email.get("id"),
            "job_title": self._extract_job_title(text),
            "company": self._extract_company(text),
            "salary": self._extract_salary(text),
            "location": self._extract_location(text),
            "application_deadline": self._extract_deadline(text),
            "required_skills": self._extract_required_skills(text),
            "relevance_score": self.calculate_relevance_score(email),
            "match_reasons": self._generate_match_reasons(text),
        }
        
        return details

    def _extract_job_title(self, text: str) -> Optional[str]:
        """Extract job title from text"""
        patterns = [
            r"(?:position|role|job):\s*([^\n,]+)",
            r"(?:hiring|recruiting|looking for)\s+(?:a|an)?\s*([^\n,]+)",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return None

    def _extract_company(self, text: str) -> Optional[str]:
        """Extract company name from text"""
        patterns = [
            r"(?:at|company|from|by)\s+([A-Z][^\n,]+?)(?:\s+is\s+hiring|,|\.)",
            r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:is\s+hiring|job|opportunity)",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1).strip()
        
        return None

    def _extract_salary(self, text: str) -> Optional[str]:
        """Extract salary range from text"""
        patterns = [
            r"\$[\d,]+(?:\s*-\s*\$[\d,]+)?",
            r"(?:salary|compensation).*?[\$£€][\d,]+",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0).strip()
        
        return None

    def _extract_location(self, text: str) -> Optional[str]:
        """Extract job location from text"""
        patterns = [
            r"(?:location|based in|located in):\s*([^\n,]+)",
            r"(?:remote|on-site|hybrid)",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0).strip()
        
        return None

    def _extract_deadline(self, text: str) -> Optional[str]:
        """Extract application deadline from text"""
        patterns = [
            r"(?:deadline|apply by|applications close).*?(\d{1,2}/\d{1,2}/\d{4})",
            r"(?:deadline|apply by).*?([A-Za-z]+\s+\d{1,2},?\s+\d{4})",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0).strip()
        
        return None

    def _extract_required_skills(self, text: str) -> List[str]:
        """Extract required skills from text"""
        skills = []
        skill_keywords = [
            "python", "sql", "snowflake", "dbt", "spark", "airflow",
            "hadoop", "hive", "cassandra", "redis", "postgresql",
            "java", "scala", "aws", "gcp", "azure", "etl", "elt"
        ]
        
        text_lower = text.lower()
        for skill in skill_keywords:
            if skill in text_lower:
                skills.append(skill.title())
        
        return list(set(skills))

    def _generate_match_reasons(self, text: str) -> List[str]:
        """Generate reasons why this job matches user's profile"""
        reasons = []
        text_lower = text.lower()
        
        if "data engineer" in text_lower:
            reasons.append("✓ Target role match")
        
        for skill in self.user_skills:
            if skill.lower() in text_lower:
                reasons.append(f"✓ You have {skill} experience")
        
        if "snowflake" in text_lower or "dbt" in text_lower:
            reasons.append("✓ Uses your current tech stack")
        
        return reasons
