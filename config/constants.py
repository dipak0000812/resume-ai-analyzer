"""
Constants and reference data for Resume AI Analyzer
Centralizes all skills, keywords, and common patterns
"""

# ============================================
# TECHNICAL SKILLS DATABASE
# ============================================

PROGRAMMING_LANGUAGES = [
    'Python', 'Java', 'JavaScript', 'C++', 'C#', 'C', 'Go', 'Rust', 'Swift',
    'Kotlin', 'TypeScript', 'PHP', 'Ruby', 'Scala', 'R', 'MATLAB', 'Perl',
    'Dart', 'Objective-C', 'Shell', 'Bash', 'PowerShell', 'SQL', 'HTML', 'CSS',
]

WEB_FRAMEWORKS = [
    'React', 'Angular', 'Vue.js', 'Svelte', 'Next.js', 'Nuxt.js',
    'Django', 'Flask', 'FastAPI', 'Express.js', 'Node.js', 'Nest.js',
    'Spring Boot', 'Spring', 'ASP.NET', '.NET Core', 'Laravel', 'Ruby on Rails',
    'jQuery', 'Bootstrap', 'Tailwind CSS', 'Material-UI', 'Chakra UI',
]

ML_AI_FRAMEWORKS = [
    'TensorFlow', 'PyTorch', 'Keras', 'Scikit-learn', 'XGBoost', 'LightGBM',
    'Pandas', 'NumPy', 'Matplotlib', 'Seaborn', 'Plotly', 'OpenCV',
    'NLTK', 'spaCy', 'Hugging Face', 'Transformers', 'LangChain',
    'JAX', 'MXNet', 'Caffe', 'YOLO', 'Detectron', 'FastAI',
]

ML_AI_CONCEPTS = [
    'Machine Learning', 'Deep Learning', 'Neural Networks', 'CNN', 'RNN', 'LSTM',
    'Transformer', 'BERT', 'GPT', 'Computer Vision', 'NLP', 'NLU', 'NLG',
    'Reinforcement Learning', 'Supervised Learning', 'Unsupervised Learning',
    'Transfer Learning', 'Fine-tuning', 'Feature Engineering', 'Model Training',
    'Hyperparameter Tuning', 'Cross-validation', 'Ensemble Methods',
    'Time Series Analysis', 'Anomaly Detection', 'Classification', 'Regression',
    'Clustering', 'Dimensionality Reduction', 'RAG', 'Prompt Engineering',
]

DATABASES = [
    'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Elasticsearch', 'Cassandra',
    'Oracle', 'SQL Server', 'SQLite', 'MariaDB', 'DynamoDB', 'Firebase',
    'Neo4j', 'CouchDB', 'InfluxDB', 'TimescaleDB', 'Supabase',
]

CLOUD_PLATFORMS = [
    'AWS', 'Azure', 'GCP', 'Google Cloud', 'IBM Cloud', 'Oracle Cloud',
    'DigitalOcean', 'Heroku', 'Vercel', 'Netlify', 'Railway',
]

DEVOPS_TOOLS = [
    'Docker', 'Kubernetes', 'Jenkins', 'GitLab CI', 'GitHub Actions',
    'CircleCI', 'Travis CI', 'Terraform', 'Ansible', 'Chef', 'Puppet',
    'Vagrant', 'Git', 'SVN', 'CI/CD', 'Prometheus', 'Grafana', 'ELK Stack',
]

MOBILE_DEVELOPMENT = [
    'React Native', 'Flutter', 'Swift', 'SwiftUI', 'Kotlin', 'Android',
    'iOS', 'Xamarin', 'Ionic', 'Cordova', 'Mobile Development',
]

DATA_TOOLS = [
    'Jupyter', 'Tableau', 'Power BI', 'Looker', 'Apache Spark', 'Hadoop',
    'Kafka', 'Airflow', 'Apache Flink', 'Databricks', 'Snowflake',
    'dbt', 'Great Expectations', 'MLflow', 'Weights & Biases',
]

TESTING_TOOLS = [
    'Jest', 'Pytest', 'JUnit', 'Selenium', 'Cypress', 'Mocha', 'Chai',
    'TestNG', 'Postman', 'Insomnia', 'Unit Testing', 'Integration Testing',
]

# Combine all technical skills
ALL_TECHNICAL_SKILLS = (
    PROGRAMMING_LANGUAGES + WEB_FRAMEWORKS + ML_AI_FRAMEWORKS + 
    ML_AI_CONCEPTS + DATABASES + CLOUD_PLATFORMS + DEVOPS_TOOLS +
    MOBILE_DEVELOPMENT + DATA_TOOLS + TESTING_TOOLS
)

# ============================================
# SOFT SKILLS
# ============================================

SOFT_SKILLS = [
    'Leadership', 'Communication', 'Teamwork', 'Problem Solving',
    'Critical Thinking', 'Time Management', 'Adaptability', 'Creativity',
    'Collaboration', 'Project Management', 'Agile', 'Scrum',
    'Analytical Skills', 'Attention to Detail', 'Public Speaking',
    'Presentation Skills', 'Mentoring', 'Coaching', 'Strategic Thinking',
]

# ============================================
# JOB ROLE KEYWORDS
# ============================================

JOB_ROLES = {
    'ml_engineer': [
        'machine learning', 'deep learning', 'model training', 'tensorflow',
        'pytorch', 'feature engineering', 'mlops', 'model deployment',
        'python', 'scikit-learn', 'data preprocessing', 'hyperparameter tuning',
    ],
    'data_scientist': [
        'data analysis', 'statistics', 'python', 'r', 'sql', 'pandas',
        'machine learning', 'data visualization', 'hypothesis testing',
        'a/b testing', 'predictive modeling', 'business intelligence',
    ],
    'software_engineer': [
        'programming', 'algorithms', 'data structures', 'system design',
        'api development', 'git', 'testing', 'debugging', 'code review',
        'version control', 'software development', 'object-oriented',
    ],
    'full_stack_developer': [
        'frontend', 'backend', 'react', 'node.js', 'javascript', 'typescript',
        'database', 'rest api', 'html', 'css', 'responsive design',
        'web development', 'microservices', 'docker',
    ],
    'devops_engineer': [
        'ci/cd', 'docker', 'kubernetes', 'jenkins', 'terraform', 'ansible',
        'aws', 'azure', 'monitoring', 'automation', 'scripting', 'git',
        'cloud infrastructure', 'deployment', 'containerization',
    ],
    'data_engineer': [
        'etl', 'data pipeline', 'sql', 'python', 'spark', 'hadoop', 'kafka',
        'airflow', 'data warehousing', 'data modeling', 'big data',
        'database design', 'data architecture', 'snowflake',
    ],
}

# ============================================
# RESUME SECTIONS
# ============================================

COMMON_RESUME_SECTIONS = [
    'summary', 'objective', 'experience', 'education', 'skills',
    'projects', 'certifications', 'achievements', 'awards',
    'publications', 'languages', 'interests', 'references',
]

# ============================================
# EDUCATION KEYWORDS
# ============================================

DEGREES = [
    "Bachelor's", "Master's", "Ph.D.", "B.Tech", "M.Tech", "B.E.", "M.E.",
    "B.S.", "M.S.", "MBA", "B.A.", "M.A.", "Associate",
]

FIELDS_OF_STUDY = [
    'Computer Science', 'Software Engineering', 'Data Science',
    'Information Technology', 'Artificial Intelligence', 'Machine Learning',
    'Electronics', 'Electrical Engineering', 'Mathematics', 'Statistics',
    'Business Administration', 'Engineering', 'Physics',
]

# ============================================
# EXPERIENCE LEVELS
# ============================================

EXPERIENCE_LEVELS = {
    'entry': {'years': (0, 2), 'keywords': ['intern', 'junior', 'associate', 'trainee']},
    'mid': {'years': (2, 5), 'keywords': ['developer', 'engineer', 'analyst']},
    'senior': {'years': (5, 10), 'keywords': ['senior', 'lead', 'principal']},
    'expert': {'years': (10, 100), 'keywords': ['architect', 'director', 'head', 'vp', 'chief']},
}

# ============================================
# ACTION VERBS (for resume improvement)
# ============================================

STRONG_ACTION_VERBS = [
    'Developed', 'Implemented', 'Designed', 'Built', 'Created', 'Engineered',
    'Optimized', 'Improved', 'Increased', 'Reduced', 'Achieved', 'Led',
    'Managed', 'Coordinated', 'Collaborated', 'Analyzed', 'Researched',
    'Deployed', 'Automated', 'Streamlined', 'Architected', 'Spearheaded',
]

WEAK_WORDS_TO_AVOID = [
    'responsible for', 'worked on', 'helped with', 'assisted',
    'participated in', 'involved in', 'contributed to',
]

# ============================================
# SCORING WEIGHTS
# ============================================

DEFAULT_WEIGHTS = {
    'skills_match': 0.35,
    'experience_match': 0.25,
    'education_match': 0.15,
    'keywords_match': 0.15,
    'project_quality': 0.10,
}

# ============================================
# UTILITY FUNCTIONS
# ============================================

def get_skills_for_role(role: str) -> list:
    """Get relevant skills for a specific job role"""
    role_key = role.lower().replace(' ', '_')
    return JOB_ROLES.get(role_key, [])

def is_technical_skill(skill: str) -> bool:
    """Check if a skill is technical"""
    return skill in ALL_TECHNICAL_SKILLS

def is_soft_skill(skill: str) -> bool:
    """Check if a skill is soft skill"""
    return skill in SOFT_SKILLS

def categorize_skills(skills: list) -> dict:
    """Categorize skills into technical and soft"""
    return {
        'technical': [s for s in skills if is_technical_skill(s)],
        'soft': [s for s in skills if is_soft_skill(s)],
    }


if __name__ == "__main__":
    print("Constants Module Loaded")
    print("=" * 50)
    print(f"✅ Total Technical Skills: {len(ALL_TECHNICAL_SKILLS)}")
    print(f"✅ Total Soft Skills: {len(SOFT_SKILLS)}")
    print(f"✅ Job Roles Defined: {len(JOB_ROLES)}")
    print(f"✅ Action Verbs: {len(STRONG_ACTION_VERBS)}")