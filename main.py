#!/usr/bin/env python
"""
Email AI Summary & Job Opportunity Analyzer
Main Application Entry Point
"""

import os
import sys
from pathlib import Path

# Create directory structure if it doesn't exist
def setup_directories():
    """Create required directory structure"""
    base_dir = Path(__file__).parent
    directories = [
        "config",
        "email_service",
        "ai_service", 
        "job_analyzer",
        "database",
        "dashboard",
        "utils",
    ]
    
    for dir_name in directories:
        dir_path = base_dir / dir_name
        dir_path.mkdir(exist_ok=True)
        init_file = dir_path / "__init__.py"
        if not init_file.exists():
            init_file.touch()
    
    print("✓ Directory structure initialized")

if __name__ == "__main__":
    setup_directories()
    print("Setup complete! Next: Configure your .env file and run 'streamlit run dashboard/app.py'")
