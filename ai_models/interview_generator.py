"""
Interview Question Generator
Uses Hugging Face Inference API (free) to generate personalized interview questions
Fallback to template-based generation if API is unavailable
"""

import requests
import json
import logging
from typing import Dict, List
import random

from config.settings import AI_CONFIG
from ai_models.prompts import (
    INTERVIEW_SYSTEM_PROMPT,
    get_interview_prompt,
    FALLBACK_QUESTIONS
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InterviewGenerator:
    """Generate personalized interview questions based on resume and job description"""
    
    def __init__(self, use_api: bool = False):
        """
        Initialize the interview generator
        
        Args:
            use_api: Whether to use Hugging Face API (requires internet)
                    If False, uses template-based generation (works offline)
        """
        self.use_api = use_api
        self.api_url = "https://api-inference.huggingface.co/models/google/flan-t5-large"
        self.headers = {"Authorization": f"Bearer {AI_CONFIG.get('hf_api_key', '')}"}
        
        # Check if we should use API
        if not AI_CONFIG.get('hf_api_key') and use_api:
            logger.warning("No Hugging Face API key found. Using template-based generation.")
            self.use_api = False
        
        logger.info(f"Interview Generator initialized (Mode: {'API' if self.use_api else 'Template-based'})")
    
    def generate_questions(
        self,
        resume_data: Dict,
        job_description: str,
        num_questions: int = 7,
        difficulty_mix: bool = True
    ) -> List[Dict]:
        """
        Generate interview questions
        
        Args:
            resume_data: Parsed resume data
            job_description: Job description text
            num_questions: Number of questions to generate
            difficulty_mix: Include easy, medium, and hard questions
            
        Returns:
            List of question dictionaries
        """
        if self.use_api:
            try:
                return self._generate_with_api(resume_data, job_description, num_questions)
            except Exception as e:
                logger.warning(f"API generation failed: {e}. Falling back to templates.")
                return self._generate_with_templates(resume_data, job_description, num_questions)
        else:
            return self._generate_with_templates(resume_data, job_description, num_questions)
    
    def _generate_with_templates(
        self,
        resume_data: Dict,
        job_description: str,
        num_questions: int
    ) -> List[Dict]:
        """
        Generate questions using smart templates (works offline)
        """
        logger.info("Generating questions using template-based approach...")
        
        questions = []
        skills = resume_data.get('skills', [])
        experience_text = resume_data.get('sections', {}).get('experience', '')
        
        # Question categories
        categories = {
            'technical': [],
            'behavioral': [],
            'situational': [],
            'project_based': []
        }
        
        # 1. Technical Questions (based on skills)
        for skill in skills[:5]:  # Focus on top skills
            categories['technical'].append({
                'question': f"Can you explain your experience with {skill} and how you've used it in production?",
                'type': 'technical',
                'difficulty': 'medium',
                'skill_focus': skill
            })
            
            categories['technical'].append({
                'question': f"What are some best practices you follow when working with {skill}?",
                'type': 'technical',
                'difficulty': 'easy',
                'skill_focus': skill
            })
        
        # 2. Behavioral Questions
        categories['behavioral'].extend([
            {
                'question': "Tell me about a time when you had to learn a new technology quickly. How did you approach it?",
                'type': 'behavioral',
                'difficulty': 'medium',
                'skill_focus': 'adaptability'
            },
            {
                'question': "Describe a challenging bug or technical problem you solved. What was your approach?",
                'type': 'behavioral',
                'difficulty': 'medium',
                'skill_focus': 'problem_solving'
            },
            {
                'question': "How do you handle disagreements with team members about technical decisions?",
                'type': 'behavioral',
                'difficulty': 'medium',
                'skill_focus': 'collaboration'
            },
        ])
        
        # 3. Situational Questions
        categories['situational'].extend([
            {
                'question': "If you had to optimize a slow-performing application, what steps would you take?",
                'type': 'situational',
                'difficulty': 'medium',
                'skill_focus': 'optimization'
            },
            {
                'question': "How would you approach designing a system that needs to handle 1 million requests per day?",
                'type': 'situational',
                'difficulty': 'hard',
                'skill_focus': 'system_design'
            },
        ])
        
        # 4. Project-Based Questions (from experience)
        if experience_text and len(experience_text) > 100:
            categories['project_based'].extend([
                {
                    'question': "Walk me through the most complex project you've worked on. What was your role?",
                    'type': 'project_based',
                    'difficulty': 'medium',
                    'skill_focus': 'experience'
                },
                {
                    'question': "What's the biggest technical challenge you've faced in your career, and how did you overcome it?",
                    'type': 'project_based',
                    'difficulty': 'hard',
                    'skill_focus': 'experience'
                },
            ])
        
        # 5. Job-Specific Questions (extract from job description)
        job_questions = self._extract_job_specific_questions(job_description, skills)
        categories['technical'].extend(job_questions)
        
        # Balance the mix
        selected_questions = []
        questions_per_category = max(1, num_questions // 4)
        
        for category, qs in categories.items():
            if qs:
                selected = random.sample(qs, min(questions_per_category, len(qs)))
                selected_questions.extend(selected)
        
        # If we need more questions, add from fallback
        while len(selected_questions) < num_questions:
            fallback = random.choice(FALLBACK_QUESTIONS)
            if fallback not in selected_questions:
                selected_questions.append(fallback)
        
        # Trim to exact number
        selected_questions = selected_questions[:num_questions]
        
        # Add question numbers
        for idx, q in enumerate(selected_questions, 1):
            q['id'] = idx
        
        logger.info(f"✅ Generated {len(selected_questions)} questions")
        return selected_questions
    
    def _extract_job_specific_questions(self, job_description: str, skills: List[str]) -> List[Dict]:
        """Extract questions specific to job requirements"""
        questions = []
        job_lower = job_description.lower()
        
        # Common job requirement patterns
        if 'api' in job_lower or 'rest' in job_lower:
            questions.append({
                'question': "Explain how you would design a RESTful API. What are the key principles you'd follow?",
                'type': 'technical',
                'difficulty': 'medium',
                'skill_focus': 'api_design'
            })
        
        if 'database' in job_lower or 'sql' in job_lower:
            questions.append({
                'question': "How do you optimize database queries for better performance? Give an example.",
                'type': 'technical',
                'difficulty': 'medium',
                'skill_focus': 'database'
            })
        
        if 'machine learning' in job_lower or 'ml' in job_lower:
            questions.append({
                'question': "Explain the difference between overfitting and underfitting. How do you prevent each?",
                'type': 'technical',
                'difficulty': 'medium',
                'skill_focus': 'machine_learning'
            })
            
            questions.append({
                'question': "Walk me through your process of deploying a machine learning model to production.",
                'type': 'technical',
                'difficulty': 'hard',
                'skill_focus': 'mlops'
            })
        
        if 'docker' in job_lower or 'kubernetes' in job_lower:
            questions.append({
                'question': "Explain your experience with containerization. Why is it important?",
                'type': 'technical',
                'difficulty': 'medium',
                'skill_focus': 'devops'
            })
        
        if 'cloud' in job_lower or 'aws' in job_lower or 'azure' in job_lower:
            questions.append({
                'question': "What cloud services have you worked with, and how did you use them in your projects?",
                'type': 'technical',
                'difficulty': 'medium',
                'skill_focus': 'cloud'
            })
        
        return questions
    
    def _generate_with_api(
        self,
        resume_data: Dict,
        job_description: str,
        num_questions: int
    ) -> List[Dict]:
        """
        Generate questions using Hugging Face API
        (Requires HF API key - free tier available)
        """
        logger.info("Generating questions using Hugging Face API...")
        
        # Prepare the prompt
        skills_str = ", ".join(resume_data.get('skills', [])[:10])
        experience = resume_data.get('sections', {}).get('experience', '')[:500]
        
        prompt = get_interview_prompt(skills_str, experience, job_description, num_questions)
        
        # Call API
        payload = {
            "inputs": prompt,
            "parameters": {
                "max_new_tokens": 500,
                "temperature": 0.7,
                "top_p": 0.9,
            }
        }
        
        try:
            response = requests.post(self.api_url, headers=self.headers, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            generated_text = result[0]['generated_text'] if isinstance(result, list) else result.get('generated_text', '')
            
            # Parse the generated questions
            questions = self._parse_generated_questions(generated_text)
            
            if len(questions) < num_questions:
                logger.warning(f"API generated only {len(questions)} questions, filling with templates")
                template_questions = self._generate_with_templates(resume_data, job_description, num_questions - len(questions))
                questions.extend(template_questions)
            
            return questions[:num_questions]
            
        except Exception as e:
            logger.error(f"API call failed: {e}")
            raise
    
    def _parse_generated_questions(self, text: str) -> List[Dict]:
        """Parse questions from generated text"""
        questions = []
        lines = text.split('\n')
        
        for idx, line in enumerate(lines, 1):
            line = line.strip()
            if line and '?' in line:
                # Clean up the question
                question = line.split('?')[0] + '?'
                question = question.lstrip('0123456789.-) ')
                
                if len(question) > 20:  # Filter out too short questions
                    questions.append({
                        'id': idx,
                        'question': question,
                        'type': 'generated',
                        'difficulty': 'medium',
                        'skill_focus': 'general'
                    })
        
        return questions
    
    def format_questions_for_display(self, questions: List[Dict]) -> str:
        """Format questions for nice display"""
        output = []
        output.append("=" * 70)
        output.append("🎤 PERSONALIZED INTERVIEW QUESTIONS")
        output.append("=" * 70)
        
        for q in questions:
            output.append(f"\n{q['id']}. [{q['type'].upper()} - {q['difficulty'].upper()}]")
            output.append(f"   {q['question']}")
            if q.get('skill_focus'):
                output.append(f"   💡 Focus: {q['skill_focus'].replace('_', ' ').title()}")
        
        output.append("\n" + "=" * 70)
        return '\n'.join(output)


# Utility function
def generate_interview_questions(resume_data: Dict, job_description: str, num_questions: int = 7) -> List[Dict]:
    """Quick wrapper function"""
    generator = InterviewGenerator(use_api=False)  # Default to template-based
    return generator.generate_questions(resume_data, job_description, num_questions)


if __name__ == "__main__":
    print("Interview Generator Module")
    print("=" * 50)
    print("✅ Interview generator ready")
    print("\nUsage:")
    print("  from ai_models.interview_generator import InterviewGenerator")
    print("  generator = InterviewGenerator()")
    print("  questions = generator.generate_questions(resume_data, job_desc)")