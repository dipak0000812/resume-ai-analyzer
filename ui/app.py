"""
Resume AI Analyzer - Futuristic AI Interface
Ultra-modern, glassmorphism design with AI theme
"""

import streamlit as st
import sys
from pathlib import Path
import json
from datetime import datetime

sys.path.append(str(Path(__file__).parent.parent))

from core.parser import ResumeParser
try:
    from core.matcher import ResumeMatcher
    MATCHER_TYPE = "🤖 Neural Network"
except ImportError:
    from core.matcher_lite import ResumeMatcherLite as ResumeMatcher
    MATCHER_TYPE = "⚡ Lite Mode"

from core.suggestions import SuggestionEngine
from ai_models.interview_generator import InterviewGenerator

# Page Config
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Futuristic CSS - Glassmorphism + Neon + Dark Theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');
    
    /* Remove default styling */
    #MainMenu, footer, header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Dark Background with particles effect */
    .stApp {
        background: #0a0e27;
        background-image: 
            radial-gradient(at 20% 30%, rgba(59, 130, 246, 0.15) 0px, transparent 50%),
            radial-gradient(at 80% 70%, rgba(147, 51, 234, 0.15) 0px, transparent 50%),
            radial-gradient(at 40% 80%, rgba(16, 185, 129, 0.1) 0px, transparent 50%);
        font-family: 'Space Grotesk', sans-serif;
    }
    
    .block-container {
        padding: 1rem 2rem !important;
        max-width: 1600px !important;
    }
    
    /* Animated Background Gradient */
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 
            0 8px 32px 0 rgba(31, 38, 135, 0.37),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.05);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .glass-card:hover {
        transform: translateY(-8px);
        border-color: rgba(59, 130, 246, 0.5);
        box-shadow: 
            0 20px 60px 0 rgba(59, 130, 246, 0.3),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.1);
    }
    
    /* Neon Text Effects */
    .neon-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 4.5rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 50%, #ec4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-size: 200% auto;
        animation: gradient 3s ease infinite;
        letter-spacing: -2px;
        text-shadow: 
            0 0 20px rgba(59, 130, 246, 0.5),
            0 0 40px rgba(139, 92, 246, 0.3);
        margin-bottom: 0.5rem;
    }
    
    .neon-subtitle {
        font-size: 1.4rem;
        color: rgba(255, 255, 255, 0.7);
        text-align: center;
        font-weight: 400;
        margin-bottom: 3rem;
    }
    
    /* AI Score Display */
    .ai-score-container {
        position: relative;
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.2) 0%, rgba(139, 92, 246, 0.2) 100%);
        border-radius: 32px;
        padding: 4rem 2rem;
        text-align: center;
        border: 2px solid rgba(59, 130, 246, 0.3);
        margin: 3rem 0;
        overflow: hidden;
    }
    
    .ai-score-container::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: conic-gradient(
            transparent, 
            rgba(59, 130, 246, 0.3), 
            transparent 30%
        );
        animation: rotate 4s linear infinite;
    }
    
    @keyframes rotate {
        100% { transform: rotate(360deg); }
    }
    
    .ai-score-inner {
        position: relative;
        z-index: 1;
    }
    
    .score-value {
        font-size: 7rem;
        font-weight: 800;
        background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 50%, #f472b6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1;
        margin: 1rem 0;
        text-shadow: 0 0 40px rgba(96, 165, 250, 0.5);
    }
    
    .score-label {
        font-size: 2rem;
        color: rgba(255, 255, 255, 0.9);
        font-weight: 600;
        margin: 1rem 0;
    }
    
    .score-desc {
        font-size: 1.2rem;
        color: rgba(255, 255, 255, 0.6);
        max-width: 700px;
        margin: 1rem auto;
        line-height: 1.6;
    }
    
    /* Metric Pills */
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .metric-pill {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 1.5rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .metric-pill::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: 0.5s;
    }
    
    .metric-pill:hover::before {
        left: 100%;
    }
    
    .metric-pill:hover {
        transform: scale(1.05);
        border-color: rgba(59, 130, 246, 0.5);
        background: rgba(59, 130, 246, 0.1);
    }
    
    .metric-icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .metric-title {
        font-size: 0.85rem;
        color: rgba(255, 255, 255, 0.5);
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .metric-number {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Keyword Chips */
    .keyword-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.8rem;
        margin: 1.5rem 0;
    }
    
    .keyword-chip {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.2) 0%, rgba(5, 150, 105, 0.2) 100%);
        border: 1px solid rgba(16, 185, 129, 0.4);
        color: #6ee7b7;
        padding: 0.7rem 1.5rem;
        border-radius: 25px;
        font-size: 0.95rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.2);
    }
    
    .keyword-chip:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.4);
        border-color: rgba(16, 185, 129, 0.8);
    }
    
    .keyword-missing {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.2) 0%, rgba(220, 38, 38, 0.2) 100%);
        border-color: rgba(239, 68, 68, 0.4);
        color: #fca5a5;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.2);
    }
    
    .keyword-missing:hover {
        box-shadow: 0 8px 25px rgba(239, 68, 68, 0.4);
        border-color: rgba(239, 68, 68, 0.8);
    }
    
    /* AI Suggestion Cards */
    .suggestion-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 4px solid;
        transition: all 0.3s ease;
    }
    
    .suggestion-critical {
        border-left-color: #ef4444;
        background: linear-gradient(90deg, rgba(239, 68, 68, 0.1) 0%, rgba(255, 255, 255, 0.03) 100%);
    }
    
    .suggestion-important {
        border-left-color: #f59e0b;
        background: linear-gradient(90deg, rgba(245, 158, 11, 0.1) 0%, rgba(255, 255, 255, 0.03) 100%);
    }
    
    .suggestion-quickwin {
        border-left-color: #10b981;
        background: linear-gradient(90deg, rgba(16, 185, 129, 0.1) 0%, rgba(255, 255, 255, 0.03) 100%);
    }
    
    .suggestion-recommended {
        border-left-color: #3b82f6;
        background: linear-gradient(90deg, rgba(59, 130, 246, 0.1) 0%, rgba(255, 255, 255, 0.03) 100%);
    }
    
    .suggestion-card:hover {
        transform: translateX(10px);
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
    }
    
    .suggestion-text {
        color: rgba(255, 255, 255, 0.85);
        font-size: 1.05rem;
        line-height: 1.7;
    }
    
    /* Interview Question Cards */
    .question-card {
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(15px);
        border-radius: 20px;
        padding: 2rem;
        margin: 1.5rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        position: relative;
        overflow: hidden;
        transition: all 0.4s ease;
    }
    
    .question-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 5px;
        height: 100%;
        background: linear-gradient(180deg, #3b82f6 0%, #8b5cf6 100%);
    }
    
    .question-card:hover {
        transform: translateY(-5px);
        border-color: rgba(59, 130, 246, 0.5);
        box-shadow: 0 15px 50px rgba(59, 130, 246, 0.3);
    }
    
    .question-header {
        display: flex;
        align-items: center;
        gap: 1.5rem;
        margin-bottom: 1.5rem;
    }
    
    .question-number {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        width: 50px;
        height: 50px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 1.4rem;
        color: white;
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.4);
    }
    
    .question-text {
        color: rgba(255, 255, 255, 0.95);
        font-size: 1.25rem;
        font-weight: 500;
        line-height: 1.7;
    }
    
    .question-tags {
        display: flex;
        gap: 1rem;
        margin-top: 1rem;
        flex-wrap: wrap;
    }
    
    .question-tag {
        background: rgba(255, 255, 255, 0.08);
        color: rgba(255, 255, 255, 0.7);
        padding: 0.5rem 1rem;
        border-radius: 12px;
        font-size: 0.9rem;
        font-family: 'JetBrains Mono', monospace;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Futuristic Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        border: none;
        padding: 1.2rem 3rem;
        border-radius: 16px;
        font-weight: 600;
        font-size: 1.15rem;
        font-family: 'Space Grotesk', sans-serif;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 
            0 10px 30px rgba(59, 130, 246, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: 0.5s;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-4px);
        box-shadow: 
            0 20px 50px rgba(59, 130, 246, 0.6),
            inset 0 1px 0 rgba(255, 255, 255, 0.3);
    }
    
    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        border: 2px dashed rgba(59, 130, 246, 0.3);
        padding: 2rem;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: rgba(59, 130, 246, 0.6);
        background: rgba(59, 130, 246, 0.05);
    }
    
    /* Text Area */
    .stTextArea textarea {
        background: rgba(15, 23, 42, 0.8) !important;
        border: 2px solid rgba(59, 130, 246, 0.3) !important;
        border-radius: 12px !important;
        color: rgba(255, 255, 255, 0.95) !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 1rem !important;
        padding: 1.5rem !important;
        line-height: 1.6 !important;
    }
    
    .stTextArea textarea::placeholder {
        color: rgba(255, 255, 255, 0.4) !important;
    }
    
    .stTextArea textarea:focus {
        border-color: rgba(59, 130, 246, 0.8) !important;
        box-shadow: 0 0 20px rgba(59, 130, 246, 0.3) !important;
        background: rgba(15, 23, 42, 0.95) !important;
    }
    
    /* Labels */
    label {
        color: rgba(255, 255, 255, 0.8) !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        margin-bottom: 0.8rem !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: rgba(255, 255, 255, 0.03);
        padding: 0.5rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px;
        padding: 1rem 2rem;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.6);
        background: transparent;
        border: none;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white !important;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4);
    }
    
    /* Navigation */
    .nav-container {
        display: flex;
        justify-content: center;
        gap: 1rem;
        margin: 2rem 0;
        flex-wrap: wrap;
    }
    
    .nav-button {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        color: rgba(255, 255, 255, 0.8);
        padding: 1rem 2rem;
        border-radius: 12px;
        font-weight: 600;
        font-size: 1rem;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .nav-button:hover {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(59, 130, 246, 0.4);
    }
    
    .nav-button-active {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        box-shadow: 0 8px 25px rgba(59, 130, 246, 0.4);
    }
    
    /* Loading Animation */
    .stSpinner > div {
        border-color: #3b82f6 transparent transparent transparent !important;
    }
    
    /* Success/Error Messages */
    .stSuccess {
        background: linear-gradient(90deg, rgba(16, 185, 129, 0.2) 0%, rgba(255, 255, 255, 0.05) 100%) !important;
        border-left: 4px solid #10b981 !important;
        border-radius: 12px !important;
        color: #6ee7b7 !important;
    }
    
    .stError {
        background: linear-gradient(90deg, rgba(239, 68, 68, 0.2) 0%, rgba(255, 255, 255, 0.05) 100%) !important;
        border-left: 4px solid #ef4444 !important;
        border-radius: 12px !important;
        color: #fca5a5 !important;
    }
    
    .stWarning {
        background: linear-gradient(90deg, rgba(245, 158, 11, 0.2) 0%, rgba(255, 255, 255, 0.05) 100%) !important;
        border-left: 4px solid #f59e0b !important;
        border-radius: 12px !important;
        color: #fcd34d !important;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #3b82f6 0%, #8b5cf6 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #60a5fa 0%, #a78bfa 100%);
    }
    
    /* Animations */
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    @keyframes glow {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    .floating {
        animation: float 3s ease-in-out infinite;
    }
    
    /* Hide Streamlit Elements */
    .stAlert {
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 12px !important;
    }
</style>
""", unsafe_allow_html=True)


def main():
    """Futuristic main app"""
    
    # Initialize session state
    if 'page' not in st.session_state:
        st.session_state.page = 'home'
    
    # Hero Section
    st.markdown("""
    <div class="glass-card">
        <h1 class="neon-title">🤖 AI RESUME ANALYZER</h1>
        <p class="neon-subtitle">Next-Generation Career Intelligence Platform</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown('<div class="nav-container">', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("🏠 HOME", key="nav_home", use_container_width=True):
            st.session_state.page = 'home'
            st.rerun()
    
    with col2:
        if st.button("📊 ANALYZE", key="nav_analyze", use_container_width=True):
            st.session_state.page = 'analyze'
            st.rerun()
    
    with col3:
        if st.button("🎤 INTERVIEW", key="nav_interview", use_container_width=True):
            st.session_state.page = 'interview'
            st.rerun()
    
    with col4:
        if st.button("ℹ️ ABOUT", key="nav_about", use_container_width=True):
            st.session_state.page = 'about'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Route to pages
    if st.session_state.page == 'home':
        show_home()
    elif st.session_state.page == 'analyze':
        show_analyze()
    elif st.session_state.page == 'interview':
        show_interview()
    else:
        show_about()


def show_home():
    """Futuristic home page"""
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: rgba(255,255,255,0.9); font-size: 2.5rem; text-align: center; margin-bottom: 2rem;">
            🚀 Welcome to the Future of Resume Analysis
        </h2>
        <p style="color: rgba(255,255,255,0.7); font-size: 1.2rem; text-align: center; line-height: 1.8; max-width: 800px; margin: 0 auto 3rem auto;">
            Powered by advanced AI and neural networks, our platform analyzes your resume against job descriptions 
            with unprecedented accuracy. Get actionable insights, personalized suggestions, and interview prep—all in one place.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div class="metric-icon">🧠</div>
            <h3 style="color: rgba(255,255,255,0.9); font-size: 1.6rem; margin: 1rem 0;">Neural Matching</h3>
            <p style="color: rgba(255,255,255,0.6); line-height: 1.7;">
                Advanced semantic analysis using sentence transformers for 60-90% accurate matching
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div class="metric-icon">⚡</div>
            <h3 style="color: rgba(255,255,255,0.9); font-size: 1.6rem; margin: 1rem 0;">Instant Analysis</h3>
            <p style="color: rgba(255,255,255,0.6); line-height: 1.7;">
                Get comprehensive resume analysis in seconds with AI-powered insights
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="glass-card" style="text-align: center;">
            <div class="metric-icon">🎯</div>
            <h3 style="color: rgba(255,255,255,0.9); font-size: 1.6rem; margin: 1rem 0;">Smart Prep</h3>
            <p style="color: rgba(255,255,255,0.6); line-height: 1.7;">
                Personalized interview questions tailored to your resume and target role
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Stats
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: rgba(255,255,255,0.9); font-size: 2rem; text-align: center; margin-bottom: 2rem;">
            Platform Statistics
        </h3>
        <div class="metric-grid">
            <div class="metric-pill">
                <div class="metric-icon">💼</div>
                <div class="metric-title">Skills Database</div>
                <div class="metric-number">500+</div>
            </div>
            <div class="metric-pill">
                <div class="metric-icon">🤖</div>
                <div class="metric-title">AI Models</div>
                <div class="metric-number">2</div>
            </div>
            <div class="metric-pill">
                <div class="metric-icon">⚡</div>
                <div class="metric-title">Analysis Speed</div>
                <div class="metric-number">&lt;5s</div>
            </div>
            <div class="metric-pill">
                <div class="metric-icon">🎯</div>
                <div class="metric-title">Accuracy</div>
                <div class="metric-number">90%</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # CTA
    st.markdown("<br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 START ANALYSIS NOW", key="cta_home", use_container_width=True):
            st.session_state.page = 'analyze'
            st.rerun()


def show_analyze():
    """Analysis page with futuristic design"""
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: rgba(255,255,255,0.9); font-size: 2.5rem; margin-bottom: 1rem;">
            📊 AI-Powered Resume Analysis
        </h2>
        <p style="color: rgba(255,255,255,0.6); font-size: 1.1rem;">
            Upload your resume and paste the job description for comprehensive AI analysis
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Upload Section
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<h3 style="color: rgba(255,255,255,0.8); margin-bottom: 1rem;">📄 Upload Resume</h3>', unsafe_allow_html=True)
        uploaded_file = st.file_uploader(
            "Choose PDF file",
            type=['pdf'],
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown('<h3 style="color: rgba(255,255,255,0.8); margin-bottom: 1rem;">📋 Job Description</h3>', unsafe_allow_html=True)
        job_description = st.text_area(
            "Paste job description",
            height=200,
            placeholder="Paste the complete job description including requirements, responsibilities...",
            label_visibility="collapsed"
        )
    
    # Analyze Button
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        analyze_btn = st.button("🔍 ANALYZE WITH AI", key="analyze_btn", use_container_width=True)
    
    if analyze_btn:
        if not uploaded_file:
            st.error("⚠️ Please upload a resume PDF!")
            return
        
        if not job_description or len(job_description) < 50:
            st.error("⚠️ Please provide a detailed job description (at least 50 characters)!")
            return
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Step 1: Save file
            status_text.text("📁 Saving resume file...")
            progress_bar.progress(10)
            temp_path = Path("data/temp_resume.pdf")
            temp_path.parent.mkdir(exist_ok=True)
            temp_path.write_bytes(uploaded_file.getvalue())
            
            # Step 2: Parse resume
            status_text.text("📄 Parsing resume... Extracting skills and experience...")
            progress_bar.progress(30)
            parser = ResumeParser()
            resume_data = parser.parse_resume(str(temp_path))
            
            # Step 3: AI Analysis
            status_text.text("🤖 AI analyzing... Running neural networks...")
            progress_bar.progress(60)
            matcher = ResumeMatcher()
            match_result = matcher.match_resume_to_job(resume_data, job_description)
            
            # Step 4: Generate suggestions
            status_text.text("💡 Generating smart suggestions...")
            progress_bar.progress(85)
            suggestion_engine = SuggestionEngine()
            suggestions = suggestion_engine.generate_suggestions(
                resume_data, job_description, match_result
            )
            
            # Step 5: Complete
            progress_bar.progress(100)
            status_text.text("✅ Analysis complete!")
            
            st.session_state['resume_data'] = resume_data
            st.session_state['match_result'] = match_result
            st.session_state['suggestions'] = suggestions
            st.session_state['job_description'] = job_description
            
            temp_path.unlink()
            
            # Clear progress indicators after 1 second
            import time
            time.sleep(1)
            progress_bar.empty()
            status_text.empty()
            
        except Exception as e:
            progress_bar.empty()
            status_text.empty()
            st.error(f"❌ Analysis Error: {str(e)}")
            st.error("Please check your resume file and try again. If the issue persists, try a different PDF.")
            import traceback
            with st.expander("🔍 Technical Details (for debugging)"):
                st.code(traceback.format_exc())
            return
        
        st.success("✅ Analysis Complete!")
        st.rerun()
    
    # Display Results
    if 'match_result' in st.session_state:
        display_futuristic_results()


def display_futuristic_results():
    """Display results with futuristic design"""
    match_result = st.session_state['match_result']
    resume_data = st.session_state['resume_data']
    suggestions = st.session_state['suggestions']
    
    score = match_result['overall_score']
    match_level = match_result['match_level']
    recommendation = match_result['recommendation']
    
    # AI Score Display
    st.markdown(f"""
    <div class="ai-score-container">
        <div class="ai-score-inner">
            <div style="color: rgba(255,255,255,0.6); font-size: 1.2rem; margin-bottom: 1rem;">
                OVERALL MATCH SCORE
            </div>
            <div class="score-value">{score}%</div>
            <div class="score-label">{match_level}</div>
            <div class="score-desc">{recommendation}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Component Scores
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: rgba(255,255,255,0.9); font-size: 2rem; margin-bottom: 2rem;">
            📊 Component Breakdown
        </h3>
        <div class="metric-grid">
    """, unsafe_allow_html=True)
    
    component_scores = match_result['component_scores']
    icons = {"skills_match": "🎯", "experience_match": "💼", "education_match": "🎓", "keyword_density": "📝"}
    
    for component, score_val in component_scores.items():
        icon = icons.get(component, "📊")
        title = component.replace('_', ' ').title()
        st.markdown(f"""
            <div class="metric-pill">
                <div class="metric-icon">{icon}</div>
                <div class="metric-title">{title}</div>
                <div class="metric-number">{score_val}%</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Keywords
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color: rgba(255,255,255,0.9); font-size: 1.8rem; margin-bottom: 1.5rem;">
                ✅ Matching Keywords
            </h3>
            <div class="keyword-container">
        """, unsafe_allow_html=True)
        
        if match_result['matching_keywords']:
            for kw in match_result['matching_keywords'][:15]:
                st.markdown(f'<div class="keyword-chip">✓ {kw}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<p style="color: rgba(255,255,255,0.5);">No direct matches found</p>', unsafe_allow_html=True)
        
        st.markdown("</div></div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color: rgba(255,255,255,0.9); font-size: 1.8rem; margin-bottom: 1.5rem;">
                ⚠️ Missing Keywords
            </h3>
            <div class="keyword-container">
        """, unsafe_allow_html=True)
        
        if match_result['missing_keywords']:
            for kw in match_result['missing_keywords'][:15]:
                st.markdown(f'<div class="keyword-chip keyword-missing">✗ {kw}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<p style="color: rgba(255,255,255,0.5);">All keywords present!</p>', unsafe_allow_html=True)
        
        st.markdown("</div></div>", unsafe_allow_html=True)
    
    # Suggestions
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: rgba(255,255,255,0.9); font-size: 2rem; margin-bottom: 1rem;">
            💡 AI-Powered Suggestions
        </h3>
        <p style="color: rgba(255,255,255,0.6); margin-bottom: 2rem;">
            Actionable recommendations to improve your resume score
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs(["🚨 CRITICAL", "⚠️ IMPORTANT", "⚡ QUICK WINS", "💡 RECOMMENDED"])
    
    with tab1:
        display_futuristic_suggestions(suggestions.get('critical', []), "critical")
    with tab2:
        display_futuristic_suggestions(suggestions.get('important', []), "important")
    with tab3:
        display_futuristic_suggestions(suggestions.get('quick_wins', []), "quickwin")
    with tab4:
        display_futuristic_suggestions(suggestions.get('recommended', []), "recommended")
    
    # Export Results Section
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: rgba(255,255,255,0.9); font-size: 1.8rem; margin-bottom: 1rem;">
            📥 Export Your Analysis
        </h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Export as Text
        export_text = f"""
RESUME ANALYSIS REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
{'='*60}

OVERALL MATCH SCORE: {score}%
Match Level: {match_level}
{recommendation}

COMPONENT BREAKDOWN:
{'='*60}
"""
        for component, score_val in match_result['component_scores'].items():
            export_text += f"- {component.replace('_', ' ').title()}: {score_val}%\n"
        
        export_text += f"""

MATCHING KEYWORDS ({len(match_result['matching_keywords'])}):
{'='*60}
"""
        for kw in match_result['matching_keywords']:
            export_text += f"✓ {kw}\n"
        
        export_text += f"""

MISSING KEYWORDS ({len(match_result['missing_keywords'])}):
{'='*60}
"""
        for kw in match_result['missing_keywords']:
            export_text += f"✗ {kw}\n"
        
        export_text += f"""

IMPROVEMENT SUGGESTIONS:
{'='*60}

CRITICAL:
"""
        for idx, sugg in enumerate(suggestions.get('critical', []), 1):
            export_text += f"{idx}. {sugg}\n"
        
        export_text += "\nIMPORTANT:\n"
        for idx, sugg in enumerate(suggestions.get('important', []), 1):
            export_text += f"{idx}. {sugg}\n"
        
        st.download_button(
            label="📄 Download as TXT",
            data=export_text,
            file_name=f"resume_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    with col2:
        # Export as JSON
        export_json = json.dumps({
            'timestamp': datetime.now().isoformat(),
            'overall_score': score,
            'match_level': match_level,
            'component_scores': match_result['component_scores'],
            'matching_keywords': match_result['matching_keywords'],
            'missing_keywords': match_result['missing_keywords'],
            'suggestions': suggestions,
        }, indent=2)
        
        st.download_button(
            label="📊 Download as JSON",
            data=export_json,
            file_name=f"resume_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )
    
    with col3:
        # Export resume info
        resume_export = json.dumps({
            'skills': resume_data.get('skills', []),
            'contact_info': resume_data.get('contact_info', {}),
            'sections': list(resume_data.get('sections', {}).keys()),
            'metadata': resume_data.get('metadata', {}),
        }, indent=2)
        
        st.download_button(
            label="📋 Download Resume Data",
            data=resume_export,
            file_name=f"resume_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )


def display_futuristic_suggestions(suggestion_list, category):
    """Display suggestions with futuristic styling"""
    if not suggestion_list:
        st.markdown("""
        <div class="glass-card">
            <p style="color: rgba(255,255,255,0.7); text-align: center; padding: 2rem;">
                ✨ Excellent! No suggestions in this category.
            </p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    for idx, suggestion in enumerate(suggestion_list, 1):
        st.markdown(f"""
        <div class="suggestion-card suggestion-{category}">
            <div class="suggestion-text">
                <strong style="color: rgba(255,255,255,0.9);">{idx}.</strong> {suggestion}
            </div>
        </div>
        """, unsafe_allow_html=True)


def show_interview():
    """Interview prep with futuristic design"""
    
    if 'resume_data' not in st.session_state:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color: rgba(255,255,255,0.9); font-size: 2rem; text-align: center;">
                ⚠️ Resume Analysis Required
            </h3>
            <p style="color: rgba(255,255,255,0.6); text-align: center; font-size: 1.1rem; margin-top: 1rem;">
                Please analyze your resume first in the ANALYZE section
            </p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: rgba(255,255,255,0.9); font-size: 2.5rem; margin-bottom: 1rem;">
            🎤 AI Interview Preparation
        </h2>
        <p style="color: rgba(255,255,255,0.6); font-size: 1.1rem;">
            Generate personalized interview questions based on your resume and target role
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        num_questions = st.slider("📊 Number of Questions", 3, 15, 7, key="num_q")
    
    with col2:
        difficulty = st.select_slider(
            "🎯 Difficulty Level",
            options=["Easy", "Balanced", "Hard"],
            value="Balanced",
            key="diff"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎯 GENERATE QUESTIONS", key="gen_q", use_container_width=True):
            with st.spinner("🤖 AI is crafting personalized questions..."):
                try:
                    generator = InterviewGenerator(use_api=False)
                    questions = generator.generate_questions(
                        st.session_state['resume_data'],
                        st.session_state.get('job_description', ''),
                        num_questions=num_questions
                    )
                    st.session_state['interview_questions'] = questions
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    return
            
            st.success("✅ Questions Generated!")
    
    # Display Questions
    if 'interview_questions' in st.session_state:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="glass-card">
            <h3 style="color: rgba(255,255,255,0.9); font-size: 2rem;">
                🎯 Your Personalized Interview Questions
            </h3>
        </div>
        """, unsafe_allow_html=True)
        
        questions = st.session_state['interview_questions']
        
        for q in questions:
            difficulty_emoji = {'easy': '🟢', 'medium': '🟡', 'hard': '🔴'}.get(q['difficulty'], '⚪')
            
            st.markdown(f"""
            <div class="question-card">
                <div class="question-header">
                    <div class="question-number">{q['id']}</div>
                    <div style="flex: 1;">
                        <div class="question-text">{q['question']}</div>
                    </div>
                </div>
                <div class="question-tags">
                    <span class="question-tag">{difficulty_emoji} {q['difficulty'].upper()}</span>
                    <span class="question-tag">📝 {q['type'].upper()}</span>
                    <span class="question-tag">💡 {q.get('skill_focus', 'General').replace('_', ' ').title()}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # Download
        st.markdown("<br>", unsafe_allow_html=True)
        questions_text = "\n\n".join([
            f"Q{q['id']}. [{q['type'].upper()} - {q['difficulty'].upper()}]\n{q['question']}\nFocus: {q.get('skill_focus', 'General')}"
            for q in questions
        ])
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.download_button(
                label="📥 DOWNLOAD ALL QUESTIONS",
                data=questions_text,
                file_name=f"interview_questions_{datetime.now().strftime('%Y%m%d')}.txt",
                mime="text/plain",
                use_container_width=True
            )


def show_about():
    """About page with futuristic design"""
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: rgba(255,255,255,0.9); font-size: 2.5rem; margin-bottom: 1rem;">
            ℹ️ About AI Resume Analyzer
        </h2>
        <p style="color: rgba(255,255,255,0.7); font-size: 1.2rem; line-height: 1.8;">
            A next-generation AI platform leveraging advanced neural networks and NLP to revolutionize 
            resume analysis and interview preparation. Built for the future of job hunting.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Technology
    st.markdown("""
    <div class="glass-card">
        <h3 style="color: rgba(255,255,255,0.9); font-size: 2rem; margin-bottom: 2rem;">
            🛠️ Technology Stack
        </h3>
        <div class="metric-grid">
            <div class="metric-pill">
                <div class="metric-icon">🎨</div>
                <div class="metric-title">Frontend</div>
                <div style="color: rgba(255,255,255,0.8); margin-top: 0.5rem;">Streamlit + Custom CSS</div>
            </div>
            <div class="metric-pill">
                <div class="metric-icon">🤖</div>
                <div class="metric-title">AI Engine</div>
                <div style="color: rgba(255,255,255,0.8); margin-top: 0.5rem;">Sentence Transformers</div>
            </div>
            <div class="metric-pill">
                <div class="metric-icon">🐍</div>
                <div class="metric-title">Backend</div>
                <div style="color: rgba(255,255,255,0.8); margin-top: 0.5rem;">Python 3.11+</div>
            </div>
            <div class="metric-pill">
                <div class="metric-icon">📊</div>
                <div class="metric-title">ML Framework</div>
                <div style="color: rgba(255,255,255,0.8); margin-top: 0.5rem;">Scikit-learn</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Features
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color: rgba(255,255,255,0.9); font-size: 1.6rem; margin-bottom: 1.5rem;">
                ✨ Core Features
            </h3>
            <ul style="color: rgba(255,255,255,0.7); font-size: 1.05rem; line-height: 2;">
                <li>Neural network-based matching</li>
                <li>60-90% accuracy range</li>
                <li>Component-wise analysis</li>
                <li>Smart skill extraction</li>
                <li>ATS optimization tips</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color: rgba(255,255,255,0.9); font-size: 1.6rem; margin-bottom: 1.5rem;">
                🚀 Coming Soon
            </h3>
            <ul style="color: rgba(255,255,255,0.7); font-size: 1.05rem; line-height: 2;">
                <li>Real-time chatbot assistant</li>
                <li>Interactive skill radar charts</li>
                <li>LinkedIn profile analyzer</li>
                <li>History tracking & saving</li>
                <li>Multi-language support</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div class="glass-card" style="text-align: center; margin-top: 3rem;">
        <p style="color: rgba(255,255,255,0.8); font-size: 1.1rem; margin-bottom: 1rem;">
            Made with 💜 using AI, Python, and Streamlit
        </p>
        <p style="color: rgba(255,255,255,0.5); font-size: 0.95rem;">
            Version 1.0.0 • October 2025 • MIT License
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()