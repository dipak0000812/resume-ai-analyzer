"""
Resume Suggestions Engine
Generates actionable improvement suggestions based on matching results
"""

from typing import Dict, List
import re
from config.constants import (
    ALL_TECHNICAL_SKILLS, STRONG_ACTION_VERBS, 
    WEAK_WORDS_TO_AVOID, JOB_ROLES
)


class SuggestionEngine:
    """Generate smart suggestions to improve resume-job match"""
    
    def __init__(self):
        self.suggestion_categories = [
            'missing_skills',
            'keyword_optimization',
            'action_verbs',
            'quantification',
            'formatting',
        ]
    
    def generate_suggestions(
        self, 
        resume_data: Dict,
        job_description: str,
        match_result: Dict
    ) -> Dict[str, List[str]]:
        """
        Generate comprehensive suggestions
        
        Args:
            resume_data: Parsed resume data
            job_description: Job description text
            match_result: Result from ResumeMatcher
            
        Returns:
            Dictionary of categorized suggestions
        """
        suggestions = {
            'critical': [],      # Must-fix items
            'important': [],     # Should-fix items
            'recommended': [],   # Nice-to-have improvements
            'quick_wins': [],    # Easy changes for big impact
        }
        
        # 1. Missing Skills Suggestions
        if match_result.get('missing_keywords'):
            suggestions['critical'].extend(
                self._suggest_missing_skills(match_result['missing_keywords'])
            )
        
        # 2. Keyword Optimization
        keyword_suggestions = self._suggest_keyword_optimization(
            resume_data, job_description
        )
        suggestions['important'].extend(keyword_suggestions)
        
        # 3. Action Verbs Enhancement
        action_verb_suggestions = self._suggest_action_verbs(resume_data)
        suggestions['recommended'].extend(action_verb_suggestions)
        
        # 4. Quantification Suggestions
        quant_suggestions = self._suggest_quantification(resume_data)
        suggestions['important'].extend(quant_suggestions)
        
        # 5. Formatting Improvements
        format_suggestions = self._suggest_formatting(resume_data)
        suggestions['quick_wins'].extend(format_suggestions)
        
        # 6. Section-specific Suggestions
        section_suggestions = self._suggest_section_improvements(resume_data, job_description)
        suggestions['recommended'].extend(section_suggestions)
        
        return suggestions
    
    def _suggest_missing_skills(self, missing_keywords: List[str]) -> List[str]:
        """Suggest adding missing skills"""
        suggestions = []
        
        if len(missing_keywords) > 0:
            # Prioritize most important missing skills
            priority_skills = missing_keywords[:5]
            
            suggestions.append(
                f"🎯 Add these high-priority skills to your resume: {', '.join(priority_skills)}"
            )
            
            if len(missing_keywords) > 5:
                suggestions.append(
                    f"📚 Also consider adding: {', '.join(missing_keywords[5:10])}"
                )
            
            suggestions.append(
                "💡 Tip: Only add skills you actually have. Consider taking online courses for missing skills."
            )
        
        return suggestions
    
    def _suggest_keyword_optimization(
        self, 
        resume_data: Dict, 
        job_description: str
    ) -> List[str]:
        """Suggest keyword optimization"""
        suggestions = []
        resume_text = resume_data.get('cleaned_text', '').lower()
        job_desc_lower = job_description.lower()
        
        # Find important keywords from job description not in resume
        important_phrases = self._extract_important_phrases(job_description)
        missing_phrases = [p for p in important_phrases if p.lower() not in resume_text]
        
        if missing_phrases:
            suggestions.append(
                f"🔑 Include these key phrases from the job description: {', '.join(missing_phrases[:3])}"
            )
        
        # Check for generic terms that should be made specific
        generic_terms = ['worked on', 'responsible for', 'helped with']
        found_generic = [term for term in generic_terms if term in resume_text]
        
        if found_generic:
            suggestions.append(
                f"✏️ Replace generic phrases like '{found_generic[0]}' with specific action verbs"
            )
        
        return suggestions
    
    def _suggest_action_verbs(self, resume_data: Dict) -> List[str]:
        """Suggest replacing weak verbs with strong action verbs"""
        suggestions = []
        resume_text = resume_data.get('cleaned_text', '')
        
        # Find weak words in resume
        weak_found = []
        for weak_word in WEAK_WORDS_TO_AVOID:
            if weak_word.lower() in resume_text.lower():
                weak_found.append(weak_word)
        
        if weak_found:
            suggestions.append(
                f"💪 Replace weak phrases: '{weak_found[0]}' → Use strong verbs like: "
                f"{', '.join(STRONG_ACTION_VERBS[:5])}"
            )
        
        # Check if resume has enough action verbs
        action_verb_count = sum(
            1 for verb in STRONG_ACTION_VERBS 
            if verb.lower() in resume_text.lower()
        )
        
        if action_verb_count < 5:
            suggestions.append(
                f"🚀 Add more action verbs to make your resume dynamic. "
                f"Current count: {action_verb_count}. Aim for 10+."
            )
        
        return suggestions
    
    def _suggest_quantification(self, resume_data: Dict) -> List[str]:
        """Suggest adding numbers and metrics"""
        suggestions = []
        resume_text = resume_data.get('cleaned_text', '')
        
        # Look for numbers/percentages in resume
        numbers_pattern = r'\d+%|\d+x|\$\d+|\d+\+|\d+ (users|customers|projects)'
        numbers_found = re.findall(numbers_pattern, resume_text, re.IGNORECASE)
        
        if len(numbers_found) < 3:
            suggestions.append(
                "📊 Add quantifiable achievements! Examples:\n"
                "   • 'Improved performance by 40%'\n"
                "   • 'Led team of 5 engineers'\n"
                "   • 'Processed 10K+ daily transactions'"
            )
        
        # Check experience section specifically
        experience = resume_data.get('sections', {}).get('experience', '')
        if experience and not re.search(r'\d+', experience):
            suggestions.append(
                "📈 Add metrics to your work experience. Quantify your impact!"
            )
        
        return suggestions
    
    def _suggest_formatting(self, resume_data: Dict) -> List[str]:
        """Suggest formatting improvements"""
        suggestions = []
        
        # Check resume length
        text_length = len(resume_data.get('cleaned_text', ''))
        
        if text_length < 1000:
            suggestions.append(
                "📄 Your resume seems short. Aim for 1-2 pages with detailed experience."
            )
        elif text_length > 5000:
            suggestions.append(
                "✂️ Consider condensing your resume. Keep it focused and under 2 pages."
            )
        
        # Check for contact info
        contact = resume_data.get('contact_info', {})
        if not contact.get('email'):
            suggestions.append(
                "📧 Add your email address to make it easy for recruiters to contact you."
            )
        
        if not contact.get('linkedin') and not contact.get('github'):
            suggestions.append(
                "🔗 Add your LinkedIn or GitHub profile to showcase your professional presence."
            )
        
        # Check sections
        sections = resume_data.get('sections', {})
        essential_sections = ['experience', 'skills', 'education']
        missing_sections = [s for s in essential_sections if s not in sections or not sections[s]]
        
        if missing_sections:
            suggestions.append(
                f"📑 Add these essential sections: {', '.join(missing_sections)}"
            )
        
        return suggestions
    
    def _suggest_section_improvements(
        self, 
        resume_data: Dict, 
        job_description: str
    ) -> List[str]:
        """Suggest improvements for specific sections"""
        suggestions = []
        sections = resume_data.get('sections', {})
        
        # Summary/Objective suggestions
        summary = sections.get('summary', '')
        if not summary or len(summary) < 50:
            suggestions.append(
                "✍️ Add a strong professional summary (2-3 sentences) highlighting your key strengths."
            )
        
        # Projects suggestions
        projects = sections.get('projects', '')
        if not projects or len(projects) < 100:
            suggestions.append(
                "🛠️ Add a Projects section showcasing 2-3 relevant projects with tech stack details."
            )
        
        # Skills organization
        skills = resume_data.get('skills', [])
        if len(skills) < 5:
            suggestions.append(
                "🎯 Expand your Skills section. Include programming languages, frameworks, and tools."
            )
        
        return suggestions
    
    def _extract_important_phrases(self, job_description: str) -> List[str]:
        """Extract important multi-word phrases from job description"""
        phrases = []
        
        # Common important patterns
        patterns = [
            r'experience (?:with|in) ([\w\s]+)',
            r'knowledge of ([\w\s]+)',
            r'proficiency in ([\w\s]+)',
            r'([\w\s]+) experience',
            r'strong ([\w\s]+) skills',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, job_description.lower())
            for match in matches:
                if isinstance(match, str) and len(match.split()) <= 4:
                    phrases.append(match.strip())
        
        return list(set(phrases))[:10]  # Return top 10 unique phrases
    
    def generate_summary(self, suggestions: Dict[str, List[str]]) -> str:
        """Generate a text summary of all suggestions"""
        summary_parts = []
        
        priority_order = ['critical', 'important', 'quick_wins', 'recommended']
        icons = {
            'critical': '🚨',
            'important': '⚠️',
            'quick_wins': '⚡',
            'recommended': '💡'
        }
        
        for category in priority_order:
            if suggestions.get(category):
                title = category.replace('_', ' ').title()
                summary_parts.append(f"\n{icons[category]} {title}:")
                for suggestion in suggestions[category]:
                    summary_parts.append(f"  • {suggestion}")
        
        return '\n'.join(summary_parts)
    
    def get_top_suggestions(self, suggestions: Dict[str, List[str]], limit: int = 5) -> List[str]:
        """Get top N most important suggestions"""
        top_suggestions = []
        
        # Priority order
        for category in ['critical', 'important', 'quick_wins', 'recommended']:
            if category in suggestions:
                top_suggestions.extend(suggestions[category])
            if len(top_suggestions) >= limit:
                break
        
        return top_suggestions[:limit]


# Utility function
def generate_suggestions(resume_data: Dict, job_description: str, match_result: Dict) -> Dict:
    """Quick wrapper function"""
    engine = SuggestionEngine()
    return engine.generate_suggestions(resume_data, job_description, match_result)


if __name__ == "__main__":
    print("Suggestion Engine Module")
    print("=" * 50)
    print("✅ Suggestion engine ready")
    print("\nUsage:")
    print("  from core.suggestions import SuggestionEngine")
    print("  engine = SuggestionEngine()")
    print("  suggestions = engine.generate_suggestions(resume_data, job_desc, match_result)")