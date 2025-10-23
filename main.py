"""
Main test script - Quick integration test
Run this to verify all modules work together
"""

import sys
from pathlib import Path

# Ensure imports work
sys.path.append(str(Path(__file__).parent))

from core.parser import ResumeParser
from core.matcher_lite import ResumeMatcherLite as ResumeMatcher
from core.suggestions import SuggestionEngine
from config.settings import validate_config
import json

MATCHER_TYPE = "Lite (TF-IDF)"


def test_full_pipeline():
    """Test the complete pipeline: Parse → Match → Suggest"""
    
    print("=" * 70)
    print("🚀 RESUME AI ANALYZER - INTEGRATION TEST")
    print("=" * 70)
    
    # Step 1: Validate Configuration
    print("\n📋 Step 1: Validating Configuration...")
    errors = validate_config()
    if errors:
        for error in errors:
            print(f"   {error}")
    else:
        print("   ✅ Configuration valid!")
    
    # Step 2: Test with sample data (since we might not have a PDF yet)
    print("\n📄 Step 2: Testing with Sample Data...")
    
    # Sample resume data (simulating parsed resume)
    sample_resume = {
        'raw_text': 'Sample resume text...',
        'cleaned_text': 'Machine Learning Engineer with 3 years experience in Python TensorFlow',
        'sections': {
            'summary': 'Experienced ML Engineer',
            'experience': 'ML Engineer at Tech Corp 2020-2023. Developed deep learning models.',
            'skills': 'Python, TensorFlow, Docker',
            'education': 'B.Tech in Computer Science'
        },
        'contact_info': {
            'email': 'test@example.com',
            'phone': '123-456-7890',
            'linkedin': 'linkedin.com/in/testuser',
            'github': 'github.com/testuser'
        },
        'skills': ['Python', 'TensorFlow', 'Docker', 'AWS', 'Machine Learning'],
        'education': [{'degree': 'B.Tech Computer Science'}],
        'experience': [{'duration': '2020-2023'}],
        'metadata': {'num_pages': 1}
    }
    
    # Sample job description
    sample_job = """
    Machine Learning Engineer
    
    We are looking for an experienced ML Engineer with:
    - 3+ years of experience in Python and TensorFlow
    - Strong knowledge of PyTorch and deep learning
    - Experience with AWS and Docker
    - Kubernetes experience is a plus
    - Bachelor's degree in Computer Science or related field
    
    Responsibilities:
    - Develop and deploy machine learning models
    - Optimize model performance
    - Collaborate with data engineers
    """
    
    print("   ✅ Sample data loaded")
    
    # Step 3: Test Matcher
    print(f"\n🎯 Step 3: Testing Resume Matcher (Lite - TF-IDF)...")
    try:
        matcher = ResumeMatcher()
        match_result = matcher.match_resume_to_job(sample_resume, sample_job)
        
        print(f"   ✅ Matching completed!")
        print(f"   📊 Overall Score: {match_result['overall_score']}%")
        print(f"   🏆 Match Level: {match_result['match_level']}")
        print(f"   ✅ Matching Keywords: {len(match_result['matching_keywords'])}")
        print(f"   ⚠️  Missing Keywords: {len(match_result['missing_keywords'])}")
        
        print(f"\n   Component Scores:")
        for component, score in match_result['component_scores'].items():
            print(f"     - {component.replace('_', ' ').title()}: {score}%")
        
    except Exception as e:
        print(f"   ❌ Error in matcher: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Step 4: Test Suggestion Engine
    print("\n💡 Step 4: Testing Suggestion Engine...")
    try:
        suggestion_engine = SuggestionEngine()
        suggestions = suggestion_engine.generate_suggestions(
            sample_resume, sample_job, match_result
        )
        
        print(f"   ✅ Suggestions generated!")
        
        # Show top suggestions
        top_suggestions = suggestion_engine.get_top_suggestions(suggestions, limit=5)
        print(f"\n   🎯 Top 5 Suggestions:")
        for i, suggestion in enumerate(top_suggestions, 1):
            # Clean up suggestion for display
            clean_sugg = suggestion.split('\n')[0][:80]
            print(f"     {i}. {clean_sugg}")
        
    except Exception as e:
        print(f"   ❌ Error in suggestions: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # Step 5: Save results
    print("\n💾 Step 5: Saving Test Results...")
    test_results = {
        'match_result': match_result,
        'suggestions': suggestions,
        'sample_resume': sample_resume,
    }
    
    output_file = Path('tests/integration_test_results.json')
    output_file.parent.mkdir(exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(test_results, f, indent=2, ensure_ascii=False)
    
    print(f"   ✅ Results saved to: {output_file}")
    
    # Final Summary
    print("\n" + "=" * 70)
    print("✅ INTEGRATION TEST COMPLETED SUCCESSFULLY!")
    print("=" * 70)
    print("\n📊 Summary:")
    print(f"   • Overall Match Score: {match_result['overall_score']}%")
    print(f"   • Match Level: {match_result['match_level']}")
    print(f"   • Total Suggestions: {sum(len(v) for v in suggestions.values())}")
    print(f"   • Missing Keywords: {len(match_result['missing_keywords'])}")
    
    print("\n🎯 Next Steps:")
    print("   1. Add a real resume PDF to: data/sample_resumes/test_resume.pdf")
    print("   2. Test with real resume: python tests/test_parser.py")
    print("   3. Continue to Interview Generator module")
    print("   4. Build the Streamlit UI")
    
    return True


def test_real_resume():
    """Test with a real resume PDF if available"""
    print("\n" + "=" * 70)
    print("🧪 TESTING WITH REAL RESUME")
    print("=" * 70)
    
    resume_path = Path("data/sample_resumes/test_resume.pdf")
    
    if not resume_path.exists():
        print(f"\n⚠️  No test resume found at: {resume_path}")
        print("   Please add a resume PDF to test the full pipeline")
        return False
    
    print(f"\n📄 Found resume: {resume_path.name}")
    
    try:
        # Parse real resume
        print("\n   Parsing resume...")
        parser = ResumeParser()
        resume_data = parser.parse_resume(str(resume_path))
        print(f"   ✅ Parsed! Found {len(resume_data['skills'])} skills")
        
        # Match with sample job
        print("\n   Matching with sample job...")
        sample_job = """
        Senior Python Developer
        Requirements:
        - 5+ years Python experience
        - Django or Flask framework
        - PostgreSQL, Redis
        - Docker, AWS experience
        - Strong problem-solving skills
        """
        
        matcher = ResumeMatcher()
        match_result = matcher.match_resume_to_job(resume_data, sample_job)
        print(f"   ✅ Match Score: {match_result['overall_score']}%")
        
        # Generate suggestions
        print("\n   Generating suggestions...")
        engine = SuggestionEngine()
        suggestions = engine.generate_suggestions(resume_data, sample_job, match_result)
        
        summary = engine.generate_summary(suggestions)
        print("\n" + summary)
        
        print("\n✅ Real resume test completed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Error testing real resume: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main entry point"""
    print("\n" + "🤖" * 35)
    print("  RESUME AI ANALYZER - Testing Suite")
    print("🤖" * 35 + "\n")
    
    # Run integration test
    success = test_full_pipeline()
    
    if success:
        # Try real resume if available
        print("\n" + "─" * 70)
        test_real_resume()
    
    print("\n" + "=" * 70)
    print("✨ Testing Complete! Ready to build Interview Generator next.")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()