"""
PROFESSIONAL Resume Matcher - Properly Calibrated
Gives REALISTIC scores (50-85% for good matches)
Uses sentence transformers with proper weighting and normalization
"""

from sentence_transformers import SentenceTransformer, util
import numpy as np
from typing import Dict, List
import logging
from pathlib import Path
import pickle
import re

from config.constants import ALL_TECHNICAL_SKILLS
from config.settings import AI_CONFIG, DATA_PATHS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ResumeMatcher:
    """Professional matcher with properly calibrated realistic scores"""
    
    def __init__(self, model_name: str = None, use_cache: bool = True):
        self.model_name = model_name or AI_CONFIG['embedding_model']
        self.use_cache = use_cache
        self.cache_file = DATA_PATHS['cache_dir'] / 'embeddings_cache.pkl'
        self.embedding_cache = self._load_cache() if use_cache else {}
        
        logger.info(f"🤖 Loading Sentence Transformer: {self.model_name}")
        try:
            self.model = SentenceTransformer(self.model_name)
            logger.info("✅ Professional matcher initialized!")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    def match_resume_to_job(self, resume_data: Dict, job_description: str) -> Dict:
        """
        Professional matching with REALISTIC, ACCURATE scores
        
        Score ranges (properly calibrated):
        - 80-95%: Excellent match (rare - perfect candidate)
        - 70-80%: Strong match (very good fit)
        - 60-70%: Good match (solid candidate)
        - 50-60%: Moderate match (some gaps)
        - Below 50%: Weak match (significant gaps)
        """
        
        # Prepare texts with intelligent weighting
        resume_text = self._prepare_resume_text(resume_data)
        
        # Get semantic embeddings
        resume_embedding = self._get_embedding(resume_text)
        job_embedding = self._get_embedding(job_description)
        
        # Calculate base semantic similarity
        semantic_similarity = float(util.cos_sim(resume_embedding, job_embedding)[0][0])
        
        # Extract skills and keywords
        resume_skills = set([s.lower() for s in resume_data.get('skills', [])])
        job_keywords = self._extract_keywords(job_description)
        job_phrases = self._extract_important_phrases(job_description)
        
        # Calculate component scores
        skills_score = self._calculate_skills_match(resume_skills, job_keywords)
        experience_score = self._calculate_experience_match(resume_data, job_description, job_embedding)
        education_score = self._calculate_education_match(resume_data, job_description)
        keyword_score = self._calculate_keyword_density(resume_data, job_phrases)
        
        # PROPERLY WEIGHTED FINAL SCORE
        # This gives realistic 50-85% ranges for most matches
        weights = {
            'semantic': 0.35,      # Semantic understanding (most important)
            'skills': 0.35,        # Exact skill matches (very important)
            'experience': 0.15,    # Experience relevance
            'keywords': 0.10,      # Keyword coverage
            'education': 0.05,     # Education match (least important)
        }
        
        # Calculate weighted score
        raw_score = (
            semantic_similarity * weights['semantic'] +
            skills_score * weights['skills'] +
            experience_score * weights['experience'] +
            keyword_score * weights['keywords'] +
            education_score * weights['education']
        )
        
        # Apply realistic calibration
        # Raw scores are typically 0.3-0.7, we map to 50-85%
        calibrated_score = self._calibrate_score(raw_score, semantic_similarity, skills_score)
        
        # Convert to percentage
        final_percentage = min(calibrated_score * 100, 95.0)
        
        # Get matching/missing keywords
        matching_keywords = list(job_keywords & resume_skills)
        missing_keywords = list(job_keywords - resume_skills)
        
        return {
            'overall_score': round(final_percentage, 2),
            'semantic_similarity': round(semantic_similarity * 100, 2),
            'component_scores': {
                'skills_match': round(skills_score * 100, 2),
                'experience_match': round(experience_score * 100, 2),
                'education_match': round(education_score * 100, 2),
                'keyword_density': round(keyword_score * 100, 2),
            },
            'matching_keywords': matching_keywords[:20],
            'missing_keywords': missing_keywords[:15],
            'recommendation': self._get_recommendation(calibrated_score),
            'match_level': self._get_match_level(calibrated_score),
            'matcher_type': '🤖 Neural Network (Sentence Transformers)',
        }
    
    def _calibrate_score(self, raw_score: float, semantic_sim: float, skills_score: float) -> float:
        """
        Calibrate raw scores to realistic ranges
        This is the KEY to getting proper 50-85% scores
        """
        
        # Base calibration: map 0.3-0.7 range to 0.5-0.85
        if raw_score < 0.3:
            calibrated = raw_score * 1.5  # Boost very low scores slightly
        elif raw_score < 0.5:
            # Map 0.3-0.5 to 0.45-0.65
            calibrated = 0.45 + (raw_score - 0.3) * 1.0
        else:
            # Map 0.5-0.7 to 0.65-0.85
            calibrated = 0.65 + (raw_score - 0.5) * 1.0
        
        # Bonus for high semantic similarity (good understanding)
        if semantic_sim > 0.6:
            calibrated += 0.05
        
        # Bonus for good skill matches
        if skills_score > 0.6:
            calibrated += 0.05
        
        # Cap at realistic maximum (even perfect resumes rarely get 95%)
        return min(calibrated, 0.92)
    
    def _prepare_resume_text(self, resume_data: Dict) -> str:
        """Prepare resume text with intelligent emphasis"""
        text_parts = []
        
        # Skills (3x weight - most important for matching)
        skills = resume_data.get('skills', [])
        if skills:
            skills_text = " ".join(skills)
            text_parts.extend([skills_text] * 3)
        
        sections = resume_data.get('sections', {})
        
        # Summary (2x weight)
        if 'summary' in sections and sections['summary']:
            text_parts.extend([sections['summary']] * 2)
        
        # Experience (2x weight)
        if 'experience' in sections and sections['experience']:
            text_parts.extend([sections['experience']] * 2)
        
        # Projects (important for freshers)
        if 'projects' in sections and sections['projects']:
            text_parts.append(sections['projects'])
        
        # Education
        if 'education' in sections and sections['education']:
            text_parts.append(sections['education'])
        
        # Fallback
        if not text_parts:
            text_parts.append(resume_data.get('cleaned_text', ''))
        
        return " ".join(text_parts)[:5000]  # Limit length
    
    def _calculate_skills_match(self, resume_skills: set, job_keywords: set) -> float:
        """Calculate skill match score"""
        if not job_keywords:
            return 0.6  # Neutral score if no clear requirements
        
        matching = len(resume_skills & job_keywords)
        required = len(job_keywords)
        
        if required == 0:
            return 0.6
        
        # Base score
        match_ratio = matching / required
        
        # Bonuses
        if matching >= required * 0.8:  # 80%+ match
            match_ratio += 0.15
        elif matching >= required * 0.6:  # 60%+ match
            match_ratio += 0.10
        
        return min(match_ratio, 1.0)
    
    def _calculate_experience_match(self, resume_data: Dict, job_description: str, job_embedding) -> float:
        """Calculate experience relevance"""
        experience_text = resume_data.get('sections', {}).get('experience', '')
        
        if not experience_text or len(experience_text) < 100:
            return 0.4  # Lower score for no experience
        
        # Semantic similarity of experience to job
        exp_embedding = self._get_embedding(experience_text[:2000])
        similarity = float(util.cos_sim(exp_embedding, job_embedding)[0][0])
        
        # Look for experience indicators
        exp_years = self._extract_years_experience(experience_text)
        if exp_years >= 3:
            similarity += 0.1
        elif exp_years >= 1:
            similarity += 0.05
        
        return min(similarity, 1.0)
    
    def _extract_years_experience(self, text: str) -> int:
        """Extract years of experience from text"""
        # Look for year ranges like "2020-2023"
        year_pattern = r'(20\d{2})\s*[-–]\s*(20\d{2}|Present|Current)'
        matches = re.findall(year_pattern, text, re.IGNORECASE)
        
        total_years = 0
        for match in matches:
            start_year = int(match[0])
            end_year = 2025 if 'present' in match[1].lower() or 'current' in match[1].lower() else int(match[1])
            total_years += max(end_year - start_year, 0)
        
        return min(total_years, 20)  # Cap at 20 years
    
    def _calculate_education_match(self, resume_data: Dict, job_description: str) -> float:
        """Calculate education match"""
        education_text = resume_data.get('sections', {}).get('education', '').lower()
        job_lower = job_description.lower()
        
        score = 0.5  # Base score
        
        # Check for degree levels
        degree_keywords = {
            'phd': ['phd', 'doctorate', 'ph.d'],
            'masters': ['master', 'm.tech', 'm.s', 'm.e', 'mba'],
            'bachelors': ['bachelor', 'b.tech', 'b.e', 'b.s'],
        }
        
        for degree_type, keywords in degree_keywords.items():
            job_requires = any(kw in job_lower for kw in keywords)
            resume_has = any(kw in education_text for kw in keywords)
            
            if job_requires and resume_has:
                score += 0.2
            elif resume_has and degree_type in ['masters', 'phd']:
                score += 0.1  # Bonus for higher education
        
        # Check for relevant fields
        if 'computer science' in education_text or 'software' in education_text:
            if 'computer' in job_lower or 'software' in job_lower:
                score += 0.15
        
        return min(score, 1.0)
    
    def _calculate_keyword_density(self, resume_data: Dict, job_phrases: List[str]) -> float:
        """Calculate how well resume covers job requirements"""
        resume_text = resume_data.get('cleaned_text', '').lower()
        
        if not job_phrases:
            return 0.6
        
        matches = sum(1 for phrase in job_phrases if phrase.lower() in resume_text)
        density = matches / len(job_phrases)
        
        # Boost if coverage is good
        if density > 0.5:
            density += 0.1
        
        return min(density, 1.0)
    
    def _extract_keywords(self, text: str) -> set:
        """Extract technical keywords from text"""
        text_lower = text.lower()
        keywords = set()
        
        for skill in ALL_TECHNICAL_SKILLS:
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, text_lower):
                keywords.add(skill.lower())
        
        return keywords
    
    def _extract_important_phrases(self, job_description: str) -> List[str]:
        """Extract important multi-word phrases"""
        phrases = set()
        text_lower = job_description.lower()
        
        patterns = [
            r'experience (?:with|in) ([\w\s-]+?)(?:\.|,|\n)',
            r'knowledge of ([\w\s-]+?)(?:\.|,|\n)',
            r'proficiency in ([\w\s-]+?)(?:\.|,|\n)',
            r'([\w\s-]+?) experience',
            r'strong ([\w\s-]+?) skills',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text_lower)
            for match in matches:
                phrase = match.strip()
                if 3 <= len(phrase) <= 40 and phrase.count(' ') <= 4:
                    phrases.add(phrase)
        
        return list(phrases)[:25]
    
    def _get_match_level(self, score: float) -> str:
        """Get match level from calibrated score"""
        if score >= 0.80:
            return "🟢 Excellent Match"
        elif score >= 0.70:
            return "🟡 Strong Match"
        elif score >= 0.60:
            return "🟠 Good Match"
        elif score >= 0.50:
            return "🟤 Moderate Match"
        else:
            return "🔴 Weak Match"
    
    def _get_recommendation(self, score: float) -> str:
        """Get actionable recommendation"""
        if score >= 0.80:
            return "🎯 Excellent match! You're a strong candidate. Apply with confidence!"
        elif score >= 0.70:
            return "✅ Strong match! Tailor your cover letter and apply."
        elif score >= 0.60:
            return "👍 Good match. Highlight relevant projects and experience in your application."
        elif score >= 0.50:
            return "⚠️ Moderate match. Add missing skills and customize your resume before applying."
        else:
            return "❌ Weak match. Consider gaining more relevant experience or focus on better-matching roles."
    
    def _get_embedding(self, text: str) -> np.ndarray:
        """Get embedding with caching"""
        text = text[:5000]
        
        if self.use_cache and text in self.embedding_cache:
            return self.embedding_cache[text]
        
        embedding = self.model.encode(text, convert_to_tensor=False, show_progress_bar=False)
        
        if self.use_cache:
            self.embedding_cache[text] = embedding
            if len(self.embedding_cache) % 20 == 0:
                self._save_cache()
        
        return embedding
    
    def _load_cache(self) -> Dict:
        """Load cache from disk"""
        if self.cache_file.exists():
            try:
                with open(self.cache_file, 'rb') as f:
                    return pickle.load(f)
            except:
                return {}
        return {}
    
    def _save_cache(self):
        """Save cache to disk"""
        try:
            self.cache_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.cache_file, 'wb') as f:
                pickle.dump(self.embedding_cache, f)
        except Exception as e:
            logger.warning(f"Failed to save cache: {e}")


def match_resume_to_job(resume_data: Dict, job_description: str) -> Dict:
    """Quick wrapper"""
    matcher = ResumeMatcher()
    return matcher.match_resume_to_job(resume_data, job_description)


if __name__ == "__main__":
    print("🤖 Professional Resume Matcher")
    print("=" * 50)
    print("✅ Properly calibrated for realistic 50-85% scores")
    print("✅ Uses Sentence Transformers")
    print("✅ Production-ready accuracy")