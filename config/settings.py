"""
Configuration settings for Resume AI Analyzer
Feature flags make it easy to enable/disable features without code changes
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# ============================================
# FEATURE FLAGS (Toggle features on/off)
# ============================================
FEATURES = {
    # MVP Features ✅
    'resume_parsing': True,
    'job_matching': True,
    'scoring': True,
    'suggestions': True,
    'interview_generation': True,
    
    # Phase 2 Features 🔮 (Set to False for now)
    'chatbot_assistant': False,
    'skill_radar_chart': False,
    'linkedin_analyzer': False,
    'user_authentication': False,
    'history_saving': False,
    'gamification': False,
}

# ============================================
# AI MODEL CONFIGURATION
# ============================================
AI_CONFIG = {
    # Embedding Model (Free - Hugging Face)
    'embedding_model': 'sentence-transformers/all-MiniLM-L6-v2',
    'embedding_cache': True,  # Cache embeddings for speed
    
    # Interview Question Generator
    'interview_model': 'openai',  # Options: 'openai', 'huggingface', 'local'
    'openai_api_key': os.getenv('OPENAI_API_KEY', ''),
    'openai_model': 'gpt-3.5-turbo',  # Cheaper option
    
    # Fallback to free model if no API key
    'fallback_model': 'google/flan-t5-base',
    
    # Generation parameters
    'max_tokens': 500,
    'temperature': 0.7,
}

# ============================================
# PARSING CONFIGURATION
# ============================================
PARSER_CONFIG = {
    'allowed_extensions': ['.pdf', '.docx'],
    'max_file_size_mb': 5,
    'extract_images': False,  # Future: Extract logos/photos
}

# ============================================
# SCORING CONFIGURATION
# ============================================
SCORING_CONFIG = {
    'similarity_threshold': 0.3,  # Minimum match score
    'weights': {
        'skills': 0.4,
        'experience': 0.3,
        'education': 0.2,
        'keywords': 0.1,
    },
    'scoring_method': 'cosine',  # Options: 'cosine', 'jaccard'
}

# ============================================
# SUGGESTIONS CONFIGURATION
# ============================================
SUGGESTIONS_CONFIG = {
    'max_suggestions': 10,
    'min_confidence': 0.5,
    'categories': [
        'missing_skills',
        'keyword_optimization',
        'experience_gaps',
        'formatting_tips',
    ]
}

# ============================================
# INTERVIEW GENERATION CONFIGURATION
# ============================================
INTERVIEW_CONFIG = {
    'num_questions': 7,
    'difficulty_levels': ['easy', 'medium', 'hard'],
    'question_types': [
        'technical',
        'behavioral',
        'situational',
        'project_based',
    ],
    'personalization': True,  # Based on resume content
}

# ============================================
# UI CONFIGURATION
# ============================================
UI_CONFIG = {
    'app_title': 'Resume AI Analyzer',
    'app_icon': '🎯',
    'theme': 'light',  # Options: 'light', 'dark'
    'show_debug_info': False,  # Show technical details
    'page_layout': 'wide',
}

# ============================================
# DATA PATHS
# ============================================
DATA_PATHS = {
    'sample_resumes': BASE_DIR / 'data' / 'sample_resumes',
    'sample_jobs': BASE_DIR / 'data' / 'sample_jobs',
    'skills_db': BASE_DIR / 'data' / 'skills_database.json',
    'cache_dir': BASE_DIR / 'data' / 'cache',
}

# Create directories if they don't exist
for path in DATA_PATHS.values():
    if not path.exists():
        path.mkdir(parents=True, exist_ok=True)

# ============================================
# LOGGING CONFIGURATION
# ============================================
LOGGING_CONFIG = {
    'level': 'INFO',  # Options: 'DEBUG', 'INFO', 'WARNING', 'ERROR'
    'log_file': BASE_DIR / 'app.log',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
}

# ============================================
# DEPLOYMENT CONFIGURATION
# ============================================
DEPLOYMENT_CONFIG = {
    'platform': 'streamlit_cloud',  # Options: 'streamlit_cloud', 'huggingface', 'render'
    'port': 8501,
    'debug_mode': False,
}

# ============================================
# HELPER FUNCTIONS
# ============================================
def is_feature_enabled(feature_name: str) -> bool:
    """Check if a feature is enabled"""
    return FEATURES.get(feature_name, False)

def get_ai_model():
    """Get the configured AI model"""
    if AI_CONFIG['interview_model'] == 'openai' and AI_CONFIG['openai_api_key']:
        return 'openai'
    return 'huggingface'

def validate_config():
    """Validate configuration settings"""
    errors = []
    
    # Check if OpenAI key is set when using OpenAI
    if AI_CONFIG['interview_model'] == 'openai' and not AI_CONFIG['openai_api_key']:
        errors.append("⚠️ OpenAI API key not set. Will use free Hugging Face model.")
    
    # Check data directories exist
    for name, path in DATA_PATHS.items():
        if not path.exists():
            errors.append(f"⚠️ Directory not found: {path}")
    
    return errors

# Run validation on import
if __name__ == "__main__":
    errors = validate_config()
    if errors:
        print("Configuration Warnings:")
        for error in errors:
            print(f"  {error}")
    else:
        print("✅ Configuration validated successfully!")