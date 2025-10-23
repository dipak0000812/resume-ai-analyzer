"""
Test Interview Generator
"""

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from ai_models.interview_generator import InterviewGenerator


def test_interview_generation():
    """Test interview question generation"""
    print("=" * 70)
    print("🧪 TESTING INTERVIEW GENERATOR")
    print("=" * 70)
    
    # Sample data
    sample_resume = {
        'skills': ['Python', 'Machine Learning', 'TensorFlow', 'Docker', 'AWS'],
        'sections': {
            'experience': 'ML Engineer at Tech Corp. Developed deep learning models for NLP.'
        }
    }
    
    sample_job = """
    Senior Machine Learning Engineer
    Requirements:
    - 5+ years Python experience
    - Deep learning expertise
    - AWS/Cloud experience
    - Strong communication skills
    """
    
    # Generate questions
    print("\n🎯 Generating Interview Questions...")
    generator = InterviewGenerator(use_api=False)  # Template-based
    questions = generator.generate_questions(sample_resume, sample_job, num_questions=7)
    
    print(f"\n✅ Generated {len(questions)} questions\n")
    
    # Display questions
    formatted = generator.format_questions_for_display(questions)
    print(formatted)
    
    # Show question breakdown
    print("\n📊 Question Breakdown:")
    types = {}
    for q in questions:
        qtype = q['type']
        types[qtype] = types.get(qtype, 0) + 1
    
    for qtype, count in types.items():
        print(f"   • {qtype.title()}: {count}")
    
    print("\n" + "=" * 70)
    print("✅ Interview Generator Test Complete!")
    print("=" * 70)


if __name__ == "__main__":
    test_interview_generation()