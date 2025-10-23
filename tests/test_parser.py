"""
Test script for Resume Parser
Run this to verify parser is working correctly
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from core.parser import ResumeParser
import json


def test_parser_basic():
    """Test basic parser functionality"""
    print("=" * 60)
    print("🧪 TESTING RESUME PARSER")
    print("=" * 60)
    
    parser = ResumeParser()
    
    # Test 1: Check supported formats
    print("\n✅ Test 1: Supported Formats")
    print(f"   Formats: {parser.supported_formats}")
    
    # Test 2: Parse a sample resume (you'll need to add a test file)
    print("\n✅ Test 2: Parse Sample Resume")
    sample_file = Path("data/sample_resumes/test_resume.pdf")
    
    if not sample_file.exists():
        print(f"   ⚠️  Sample file not found: {sample_file}")
        print(f"   📝 Please add a test resume PDF to: {sample_file}")
        print("\n   To test manually, use:")
        print("   >>> from core.parser import ResumeParser")
        print("   >>> parser = ResumeParser()")
        print("   >>> result = parser.parse_resume('your_resume.pdf')")
        return
    
    try:
        result = parser.parse_resume(str(sample_file))
        
        print(f"   ✅ File parsed successfully!")
        print(f"\n   📊 Extraction Results:")
        print(f"   - Raw text length: {len(result['raw_text'])} chars")
        print(f"   - Cleaned text length: {len(result['cleaned_text'])} chars")
        print(f"   - Sections found: {len(result['sections'])}")
        print(f"   - Skills found: {len(result['skills'])}")
        print(f"   - Pages: {result['metadata']['num_pages']}")
        
        print(f"\n   📧 Contact Info:")
        for key, value in result['contact_info'].items():
            if value:
                print(f"   - {key.title()}: {value}")
        
        print(f"\n   🎯 Extracted Skills (first 10):")
        for skill in result['skills'][:10]:
            print(f"   - {skill}")
        
        print(f"\n   📚 Sections Detected:")
        for section in result['sections'].keys():
            print(f"   - {section.title()}")
        
        # Save detailed results to JSON
        output_file = Path("tests/parser_output.json")
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"\n   💾 Full results saved to: {output_file}")
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_text_extraction():
    """Test text extraction specifically"""
    print("\n" + "=" * 60)
    print("🧪 TESTING TEXT EXTRACTION")
    print("=" * 60)
    
    parser = ResumeParser()
    
    # Test with a simple text pattern
    test_text = """
    John Doe
    john.doe@email.com | +1-234-567-8900
    linkedin.com/in/johndoe | github.com/johndoe
    
    SUMMARY
    Experienced Machine Learning Engineer with expertise in Python and TensorFlow.
    
    SKILLS
    Python, TensorFlow, PyTorch, Docker, AWS, React
    
    EXPERIENCE
    ML Engineer at Tech Corp
    2020 - Present
    - Developed deep learning models
    - Improved model accuracy by 25%
    """
    
    # Test contact extraction
    print("\n✅ Test: Contact Info Extraction")
    contact = parser._extract_contact_info(test_text)
    print(f"   Email: {contact['email']}")
    print(f"   Phone: {contact['phone']}")
    print(f"   LinkedIn: {contact['linkedin']}")
    print(f"   GitHub: {contact['github']}")
    
    # Test skill extraction
    print("\n✅ Test: Skill Extraction")
    skills = parser._extract_skills(test_text)
    print(f"   Skills found: {skills}")
    
    # Test section extraction
    print("\n✅ Test: Section Extraction")
    sections = parser._extract_sections(test_text)
    print(f"   Sections: {list(sections.keys())}")


def test_error_handling():
    """Test error handling"""
    print("\n" + "=" * 60)
    print("🧪 TESTING ERROR HANDLING")
    print("=" * 60)
    
    parser = ResumeParser()
    
    # Test 1: Non-existent file
    print("\n✅ Test: Non-existent file")
    try:
        parser.parse_resume("nonexistent.pdf")
        print("   ❌ Should have raised FileNotFoundError")
    except FileNotFoundError:
        print("   ✅ Correctly raised FileNotFoundError")
    
    # Test 2: Unsupported format
    print("\n✅ Test: Unsupported file format")
    try:
        # Create a dummy file with wrong extension
        dummy_file = Path("tests/test.txt")
        dummy_file.touch()
        parser.parse_resume(str(dummy_file))
        dummy_file.unlink()
        print("   ❌ Should have raised ValueError")
    except ValueError:
        print("   ✅ Correctly raised ValueError")
        if dummy_file.exists():
            dummy_file.unlink()


def print_usage_instructions():
    """Print usage instructions"""
    print("\n" + "=" * 60)
    print("📖 PARSER USAGE INSTRUCTIONS")
    print("=" * 60)
    print("""
To use the parser in your code:

1. Basic usage:
   ```python
   from core.parser import ResumeParser
   
   parser = ResumeParser()
   result = parser.parse_resume('path/to/resume.pdf')
   
   print(result['skills'])
   print(result['contact_info'])
   print(result['sections'])
   ```

2. Quick function:
   ```python
   from core.parser import parse_resume
   
   result = parse_resume('path/to/resume.pdf')
   ```

3. Access specific data:
   ```python
   result = parser.parse_resume('resume.pdf')
   
   # Get skills
   skills = result['skills']
   
   # Get email
   email = result['contact_info']['email']
   
   # Get experience section
   experience = result['sections'].get('experience', '')
   
   # Get metadata
   num_pages = result['metadata']['num_pages']
   ```
""")


if __name__ == "__main__":
    print("\n🚀 Starting Resume Parser Tests...\n")
    
    # Run all tests
    test_parser_basic()
    test_text_extraction()
    test_error_handling()
    print_usage_instructions()
    
    print("\n" + "=" * 60)
    print("✅ ALL TESTS COMPLETED")
    print("=" * 60)
    print("\n💡 Next Steps:")
    print("   1. Add a test resume PDF to: data/sample_resumes/test_resume.pdf")
    print("   2. Run this test again to verify parsing")
    print("   3. Move on to building the matcher module")
    print("\n")