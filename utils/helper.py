"""
Setup helper for first-time model downloads
"""

from pathlib import Path
import logging

logger = logging.getLogger(__name__)


def check_model_downloaded(model_name: str = "sentence-transformers/all-MiniLM-L6-v2") -> bool:
    """Check if sentence transformer model is already downloaded"""
    from sentence_transformers import SentenceTransformer
    
    try:
        # Try to load model (will download if not present)
        cache_dir = Path.home() / '.cache' / 'torch' / 'sentence_transformers'
        model_path = cache_dir / model_name.replace('/', '_')
        
        if model_path.exists():
            logger.info("✅ Model already downloaded")
            return True
        else:
            logger.info("⏳ Model not found, will download on first use...")
            return False
    except:
        return False


def download_model_with_progress(model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    """Download model with progress indication"""
    import streamlit as st
    from sentence_transformers import SentenceTransformer
    
    with st.spinner(f"⏳ First-time setup: Downloading AI model ({model_name})... This may take 1-2 minutes."):
        try:
            model = SentenceTransformer(model_name)
            logger.info("✅ Model downloaded successfully")
            return model
        except Exception as e:
            logger.error(f"Failed to download model: {e}")
            raise


def verify_dependencies():
    """Verify all required packages are installed"""
    required = {
        'streamlit': 'Streamlit',
        'sentence_transformers': 'Sentence Transformers',
        'sklearn': 'Scikit-learn',
        'pandas': 'Pandas',
        'numpy': 'NumPy',
        'fitz': 'PyMuPDF',
    }
    
    missing = []
    for package, name in required.items():
        try:
            __import__(package)
        except ImportError:
            missing.append(name)
    
    return missing


if __name__ == "__main__":
    print("🔍 Checking dependencies...")
    missing = verify_dependencies()
    if missing:
        print(f"❌ Missing: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
    else:
        print("✅ All dependencies installed")
    
    print("\n🔍 Checking model...")
    if check_model_downloaded():
        print("✅ Model ready")
    else:
        print("⏳ Model will download on first use")