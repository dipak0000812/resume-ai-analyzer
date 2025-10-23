"""
Resume Parser Module
Extracts text and structured data from PDF resumes
Supports: PDF files (expandable to DOCX later)
"""

import re
import fitz  # PyMuPDF
import pdfplumber
from pathlib import Path
from typing import Dict, List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ResumeParser:
    """Parse resume files and extract structured information"""
    
    def __init__(self):
        self.supported_formats = ['.pdf', '.docx']
        
    def parse_resume(self, file_path: str) -> Dict:
        """
        Main method to parse resume
        
        Args:
            file_path: Path to resume file
            
        Returns:
            Dictionary with extracted data
        """
        file_path = Path(file_path)
        
        # Validate file
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
            
        if file_path.suffix.lower() not in self.supported_formats:
            raise ValueError(f"Unsupported format: {file_path.suffix}")
        
        # Extract text based on file type
        if file_path.suffix.lower() == '.pdf':
            raw_text = self._extract_pdf_text(file_path)
        else:
            raise NotImplementedError("DOCX support coming in Phase 2")
        
        # Clean and structure the text
        cleaned_text = self._clean_text(raw_text)
        sections = self._extract_sections(cleaned_text)
        
        # Extract specific information
        contact_info = self._extract_contact_info(cleaned_text)
        skills = self._extract_skills(cleaned_text)
        education = self._extract_education(cleaned_text)
        experience = self._extract_experience(cleaned_text)
        
        return {
            'raw_text': raw_text,
            'cleaned_text': cleaned_text,
            'sections': sections,
            'contact_info': contact_info,
            'skills': skills,
            'education': education,
            'experience': experience,
            'metadata': {
                'file_name': file_path.name,
                'file_size': file_path.stat().st_size,
                'num_pages': self._get_page_count(file_path),
            }
        }
    
    def _extract_pdf_text(self, file_path: Path) -> str:
        """Extract text from PDF using PyMuPDF (fast) with pdfplumber fallback"""
        try:
            # Try PyMuPDF first (faster)
            doc = fitz.open(file_path)
            text = ""
            for page in doc:
                text += page.get_text()
            doc.close()
            
            # If text is empty or too short, try pdfplumber
            if len(text.strip()) < 100:
                logger.info("PyMuPDF returned minimal text, trying pdfplumber...")
                with pdfplumber.open(file_path) as pdf:
                    text = ""
                    for page in pdf.pages:
                        text += page.extract_text() or ""
            
            return text
            
        except Exception as e:
            logger.error(f"Error extracting PDF text: {e}")
            raise
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize extracted text"""
        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep important ones
        text = re.sub(r'[^\w\s@.+\-(),;:/]', '', text)
        
        # Normalize line breaks
        text = text.replace('\n\n', '\n').strip()
        
        return text
    
    def _extract_sections(self, text: str) -> Dict[str, str]:
        """
        Extract common resume sections
        Returns dict with section names as keys
        """
        sections = {}
        
        # Common section headers (case-insensitive)
        section_patterns = {
            'summary': r'(?i)(summary|objective|profile|about)',
            'experience': r'(?i)(experience|employment|work history)',
            'education': r'(?i)(education|academic|qualification)',
            'skills': r'(?i)(skills|technical skills|competencies)',
            'projects': r'(?i)(projects|portfolio)',
            'certifications': r'(?i)(certification|licenses)',
            'achievements': r'(?i)(achievements|awards|honors)',
        }
        
        # Split text by potential section headers
        lines = text.split('\n')
        current_section = 'header'
        section_content = {current_section: []}
        
        for line in lines:
            line_lower = line.lower().strip()
            
            # Check if line is a section header
            matched_section = None
            for section_name, pattern in section_patterns.items():
                if re.search(pattern, line_lower) and len(line.split()) < 5:
                    matched_section = section_name
                    break
            
            if matched_section:
                current_section = matched_section
                section_content[current_section] = []
            else:
                if current_section not in section_content:
                    section_content[current_section] = []
                section_content[current_section].append(line)
        
        # Join content for each section
        sections = {k: '\n'.join(v).strip() for k, v in section_content.items() if v}
        
        return sections
    
    def _extract_contact_info(self, text: str) -> Dict[str, Optional[str]]:
        """Extract contact information"""
        contact_info = {
            'email': None,
            'phone': None,
            'linkedin': None,
            'github': None,
        }
        
        # Email pattern
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            contact_info['email'] = emails[0]
        
        # Phone pattern (various formats)
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        phones = re.findall(phone_pattern, text)
        if phones:
            contact_info['phone'] = ''.join(phones[0]) if isinstance(phones[0], tuple) else phones[0]
        
        # LinkedIn
        linkedin_pattern = r'linkedin\.com/in/[\w-]+'
        linkedin = re.search(linkedin_pattern, text.lower())
        if linkedin:
            contact_info['linkedin'] = linkedin.group()
        
        # GitHub
        github_pattern = r'github\.com/[\w-]+'
        github = re.search(github_pattern, text.lower())
        if github:
            contact_info['github'] = github.group()
        
        return contact_info
    
    def _extract_skills(self, text: str) -> List[str]:
        """
        Extract skills from resume
        Uses keyword matching (will be enhanced with ML later)
        """
        # Common tech skills (will be moved to constants.py)
        common_skills = [
            # Programming Languages
            'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'go', 'rust',
            'typescript', 'php', 'swift', 'kotlin', 'r', 'matlab', 'scala',
            
            # Web Technologies
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express',
            'django', 'flask', 'fastapi', 'spring', 'asp.net',
            
            # Data Science & ML
            'machine learning', 'deep learning', 'nlp', 'computer vision',
            'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'pandas',
            'numpy', 'matplotlib', 'seaborn', 'data analysis',
            
            # Databases
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'oracle', 'sqlite', 'dynamodb',
            
            # Cloud & DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins',
            'git', 'ci/cd', 'terraform', 'ansible',
            
            # Other
            'agile', 'scrum', 'rest api', 'graphql', 'microservices',
        ]
        
        text_lower = text.lower()
        found_skills = []
        
        for skill in common_skills:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.append(skill.title())
        
        return list(set(found_skills))  # Remove duplicates
    
    def _extract_education(self, text: str) -> List[Dict]:
        """Extract education information"""
        education = []
        
        # Common degree patterns
        degree_patterns = [
            r'\b(B\.?S\.?|Bachelor|B\.?Tech|B\.?E\.?)\s+(?:of|in)?\s+[\w\s]+',
            r'\b(M\.?S\.?|Master|M\.?Tech|MBA)\s+(?:of|in)?\s+[\w\s]+',
            r'\b(Ph\.?D\.?|Doctorate)\s+(?:of|in)?\s+[\w\s]+',
        ]
        
        for pattern in degree_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                education.append({
                    'degree': match if isinstance(match, str) else ' '.join(match),
                    'details': 'Extracted from resume'
                })
        
        return education
    
    def _extract_experience(self, text: str) -> List[Dict]:
        """Extract work experience (basic version)"""
        experience = []
        
        # Look for year patterns (e.g., 2020-2023, 2020-Present)
        year_pattern = r'(\d{4})\s*[-–]\s*(\d{4}|Present|Current)'
        matches = re.findall(year_pattern, text, re.IGNORECASE)
        
        for match in matches:
            experience.append({
                'duration': f"{match[0]} - {match[1]}",
                'details': 'Extracted work period'
            })
        
        return experience
    
    def _get_page_count(self, file_path: Path) -> int:
        """Get number of pages in PDF"""
        try:
            doc = fitz.open(file_path)
            count = len(doc)
            doc.close()
            return count
        except:
            return 0


# Utility function for quick parsing
def parse_resume(file_path: str) -> Dict:
    """Quick wrapper function for parsing"""
    parser = ResumeParser()
    return parser.parse_resume(file_path)


if __name__ == "__main__":
    # Test the parser
    print("Resume Parser Module")
    print("=" * 50)
    print("✅ Parser ready for testing")
    print("\nUsage:")
    print("  from core.parser import ResumeParser")
    print("  parser = ResumeParser()")
    print("  result = parser.parse_resume('path/to/resume.pdf')")