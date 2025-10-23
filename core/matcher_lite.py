"""
Lightweight Resume Matcher (No PyTorch Required)
Uses TF-IDF and sklearn only - works immediately!
This is a fallback while PyTorch installs, or can be used standalone
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import Dict, List
import logging

from config.constants import ALL_TECHNICAL_SKILLS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ResumeMatcherLite:
    """Lightweight matcher using TF-IDF (no heavy dependencies)"""
    
    def __init__(self):
        """Initialize the lightweight matcher"""
        logger.info("✅ Lightweight Matcher initialized (TF-IDF based)")
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2),  # Use unigrams and bigrams
        )
    
    def match_resume_to_job(
        self, 
        resume_data: Dict, 
        job_description: str
    ) -> Dict:
        """
        Match resume to job using TF-IDF
        
        Args:
            resume_data: Parsed resume data
            job_description: Job description text
            
        Returns:
            Dictionary with match scores and details
        """
        # Prepare texts
        resume_text = self._prepare_resume_text(resume_data)
        
        # Vectorize
        try:
            vectors = self.vectorizer.fit_transform([resume_text, job_description])
            resume_vec = vectors[0:1]
            job_vec = vectors[1:2]
            
            # Calculate similarity
            overall_score = cosine_similarity(resume_vec, job_vec)[0][0]
        except Exception as e:
            logger.warning(f"Vectorization failed: {e}, using fallback")
            overall_score = self._fallback_similarity(resume_text, job_description)
        
        # Calculate component scores
        component_scores = self._calculate_component_scores(resume_data, job_description)
        
        # Extract keywords
        job_keywords = self._extract_keywords(job_description)
        resume_keywords = set([s.lower() for s in resume_data.get('skills', [])])
        
        matching_keywords = list(job_keywords & resume_keywords)
        missing_keywords = list(job_keywords - resume_keywords)
        
        return {
            'overall_score': round(overall_score * 100, 2),
            'component_scores': component_scores,
            'matching_keywords': matching_keywords,
            'missing_keywords': missing_keywords,
            'recommendation': self._get_recommendation(overall_score),
            'match_level': self._get_match_level(overall_score),
            'matcher_type': 'TF-IDF (Lightweight)',
        }
    
    def _prepare_resume_text(self, resume_data: Dict) -> str:
        """Combine relevant resume sections"""
        text_parts = []
        
        # Add skills with higher weight
        if resume_data.get('skills'):
            skills_text = " ".join(resume_data['skills']) + " "
            text_parts.append(skills_text * 3)  # Repeat 3x for weight
        
        # Add sections
        sections = resume_data.get('sections', {})
        priority_sections = ['summary', 'experience', 'projects', 'skills']
        
        for section in priority_sections:
            if section in sections and sections[section]:
                text_parts.append(sections[section])
        
        if not text_parts:
            text_parts.append(resume_data.get('cleaned_text', ''))
        
        return " ".join(text_parts)
    
    def _fallback_similarity(self, text1: str, text2: str) -> float:
        """Simple fallback similarity (keyword overlap)"""
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        if not words1 or not words2:
            return 0.0
        
        overlap = len(words1 & words2)
        total = len(words1 | words2)
        
        return overlap / total if total > 0 else 0.0
    
    def _calculate_component_scores(
        self, 
        resume_data: Dict, 
        job_description: str
    ) -> Dict[str, float]:
        """Calculate component scores"""
        scores = {}
        
        # Skills Match
        resume_skills = set([s.lower() for s in resume_data.get('skills', [])])
        job_keywords = self._extract_keywords(job_description)
        
        if job_keywords:
            skills_overlap = len(resume_skills & job_keywords) / len(job_keywords)
            scores['skills_match'] = round(skills_overlap * 100, 2)
        else:
            scores['skills_match'] = 0.0
        
        # Experience Match (keyword-based)
        experience_text = resume_data.get('sections', {}).get('experience', '').lower()
        job_desc_lower = job_description.lower()
        
        exp_keywords = ['developed', 'built', 'led', 'managed', 'implemented', 'designed']
        exp_matches = sum(1 for kw in exp_keywords if kw in experience_text)
        scores['experience_match'] = round(min(exp_matches / 3 * 100, 100), 2)
        
        # Education Match
        education_text = resume_data.get('sections', {}).get('education', '').lower()
        edu_keywords = ['bachelor', 'master', 'phd', 'degree', 'computer science']
        edu_matches = sum(1 for kw in edu_keywords if kw in education_text and kw in job_desc_lower)
        scores['education_match'] = round(min(edu_matches / 2 * 100, 100), 2)
        
        # Keyword Density
        resume_text = resume_data.get('cleaned_text', '').lower()
        keyword_count = sum(1 for kw in job_keywords if kw in resume_text)
        if job_keywords:
            scores['keyword_density'] = round(keyword_count / len(job_keywords) * 100, 2)
        else:
            scores['keyword_density'] = 0.0
        
        return scores
    
    def _extract_keywords(self, text: str) -> set:
        """Extract technical keywords from text"""
        text_lower = text.lower()
        keywords = set()
        
        for skill in ALL_TECHNICAL_SKILLS:
            if skill.lower() in text_lower:
                keywords.add(skill.lower())
        
        return keywords
    
    def _get_match_level(self, score: float) -> str:
        """Convert score to match level"""
        if score >= 0.8:
            return "Excellent Match"
        elif score >= 0.65:
            return "Strong Match"
        elif score >= 0.5:
            return "Good Match"
        elif score >= 0.35:
            return "Moderate Match"
        else:
            return "Weak Match"
    
    def _get_recommendation(self, score: float) -> str:
        """Get recommendation based on score"""
        if score >= 0.8:
            return "Your resume is an excellent match! Apply with confidence."
        elif score >= 0.65:
            return "Strong match! Consider highlighting relevant projects."
        elif score >= 0.5:
            return "Good match. Add more relevant keywords and skills."
        elif score >= 0.35:
            return "Moderate match. Consider tailoring your resume more specifically."
        else:
            return "Weak match. Significant resume customization needed for this role."


# Utility function
def match_resume_to_job(resume_data: Dict, job_description: str) -> Dict:
    """Quick wrapper function"""
    matcher = ResumeMatcherLite()
    return matcher.match_resume_to_job(resume_data, job_description)


if __name__ == "__main__":
    print("Lightweight Resume Matcher")
    print("=" * 50)
    print("✅ TF-IDF based matcher (no PyTorch required)")
    print("   Fast, lightweight, works immediately!")
    print("\nUsage:")
    print("  from core.matcher_lite import ResumeMatcherLite")
    print("  matcher = ResumeMatcherLite()")
    print("  result = matcher.match_resume_to_job(resume_data, job_desc)")