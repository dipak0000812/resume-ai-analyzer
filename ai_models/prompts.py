"""
Prompt templates for AI models
Centralized location for all LLM prompts
"""

# System prompt for interview generation
INTERVIEW_SYSTEM_PROMPT = """You are an expert technical interviewer. 
Generate relevant, insightful interview questions based on the candidate's resume and the job description.
Focus on their actual skills and experience."""

def get_interview_prompt(skills: str, experience: str, job_description: str, num_questions: int = 7) -> str:
    """
    Generate prompt for interview question generation
    
    Args:
        skills: Comma-separated skills from resume
        experience: Experience section text
        job_description: Job description text
        num_questions: Number of questions to generate
        
    Returns:
        Formatted prompt string
    """
    prompt = f"""Generate {num_questions} interview questions for a candidate with the following profile:

Skills: {skills}

Experience: {experience[:300]}

Job Description: {job_description[:400]}

Generate a mix of:
- Technical questions about their skills
- Behavioral questions about their experience
- Situational questions relevant to the role

Format each question on a new line numbered 1-{num_questions}.
"""
    return prompt


# Fallback questions (used when API fails or for template-based generation)
FALLBACK_QUESTIONS = [
    {
        'question': "Tell me about yourself and your background in this field.",
        'type': 'behavioral',
        'difficulty': 'easy',
        'skill_focus': 'introduction'
    },
    {
        'question': "What interests you about this role and our company?",
        'type': 'behavioral',
        'difficulty': 'easy',
        'skill_focus': 'motivation'
    },
    {
        'question': "Describe your approach to debugging a complex issue.",
        'type': 'technical',
        'difficulty': 'medium',
        'skill_focus': 'problem_solving'
    },
    {
        'question': "How do you stay updated with the latest technologies and trends in your field?",
        'type': 'behavioral',
        'difficulty': 'easy',
        'skill_focus': 'learning'
    },
    {
        'question': "Tell me about a project where you had to make important technical decisions.",
        'type': 'project_based',
        'difficulty': 'medium',
        'skill_focus': 'decision_making'
    },
    {
        'question': "How do you prioritize tasks when working on multiple projects?",
        'type': 'behavioral',
        'difficulty': 'medium',
        'skill_focus': 'time_management'
    },
    {
        'question': "Describe a situation where you had to work with a difficult team member.",
        'type': 'behavioral',
        'difficulty': 'medium',
        'skill_focus': 'teamwork'
    },
    {
        'question': "What's your approach to code review? What do you look for?",
        'type': 'technical',
        'difficulty': 'medium',
        'skill_focus': 'code_quality'
    },
    {
        'question': "How do you handle tight deadlines and pressure?",
        'type': 'behavioral',
        'difficulty': 'medium',
        'skill_focus': 'stress_management'
    },
    {
        'question': "Where do you see yourself in 3-5 years professionally?",
        'type': 'behavioral',
        'difficulty': 'easy',
        'skill_focus': 'career_goals'
    },
]


# Career advice prompt
def get_career_advice_prompt(resume_summary: str, career_goal: str) -> str:
    """Generate prompt for career advice"""
    return f"""Based on this resume summary:
{resume_summary}

And this career goal:
{career_goal}

Provide 3-5 actionable pieces of career advice."""


# Resume improvement prompt
def get_resume_improvement_prompt(resume_text: str, target_role: str) -> str:
    """Generate prompt for resume improvement suggestions"""
    return f"""Analyze this resume for the role of {target_role}:

{resume_text[:1000]}

Provide specific suggestions to improve this resume for the target role."""