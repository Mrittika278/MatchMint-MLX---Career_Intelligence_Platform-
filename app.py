
import streamlit as st
import requests
import json
import os
from typing import Dict, List, Tuple, Optional
import PyPDF2
from PIL import Image
from datetime import datetime
import time

# CONSTANTS & CONFIGURATION

# Page Configuration
PAGE_ICON = "🎯"
PAGE_TITLE = "MatchMint MLX - Skill Gap Navigator"
APP_NAME = "MatchMint MLX"
APP_TAGLINE = "Microsoft learn Experience"

# Color Scheme
COLOR_PRIMARY = "#6B2C5F"  # Purple/Maroon
COLOR_PRIMARY_DARK = "#4a1f47"
COLOR_SECONDARY = "#8B3A62"
COLOR_SUCCESS = "#228b22"  # Green
COLOR_WARNING = "#4169e1"  # Blue
COLOR_DANGER = "#dc143c"   # Red
COLOR_BACKGROUND = "#f5f5f5"
COLOR_WHITE = "#ffffff"
COLOR_TEXT = "#333333"
COLOR_BORDER = "#333333"

# API Configuration
LANGUAGE_KEY = os.getenv("LANGUAGE_KEY")
LANGUAGE_ENDPOINT = os.getenv("LANGUAGE_ENDPOINT")
VISION_KEY = os.getenv("VISION_KEY")
VISION_ENDPOINT = os.getenv("VISION_ENDPOINT")

# Page Configuration
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="collapsed"
)


# SKILL DATABASE & MAPPINGS


TECHNICAL_SKILLS_DB = {
    # Programming Languages
    "python", "java", "javascript", "typescript", "csharp", "cpp", "c++", 
    "go", "rust", "scala", "kotlin", "ruby", "php", "swift", "objective-c",
    
    # Frontend Frameworks
    "react", "angular", "vue", "svelte", "ember", "next.js", "nuxt",
    
    # Backend Frameworks
    "nodejs", "node.js", "express", "django", "flask", "fastapi", "spring", 
    "spring boot", "asp.net", "laravel", "rails",
    
    # Databases
    "sql", "mongodb", "postgresql", "mysql", "cosmosdb", "dynamodb", 
    "redis", "elasticsearch", "cassandra", "neo4j",
    
    # Cloud & DevOps
    "azure", "aws", "gcp", "google cloud", "kubernetes", "docker", 
    "ci/cd", "devops", "jenkins", "gitlab ci", "github actions",
    
    # Data & ML
    "machine learning", "ai", "deep learning", "nlp", "computer vision",
    "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy", "spark",
    
    # APIs & Architecture
    "rest api", "graphql", "microservices", "cloud", "serverless", 
    "api design", "soap",
    
    # Version Control
    "git", "github", "gitlab", "bitbucket", "svn",
    
    # Methodologies
    "agile", "scrum", "kanban", "waterfall", "lean",
    
    # Project Management
    "jira", "asana", "trello", "confluence",
    
    # Azure Specific
    "azure app service", "azure functions", "azure sql", 
    "azure cognitive services", "azure data lake", "azure synapse",
    
    # Data Engineering
    "data engineering", "etl", "data pipeline", "big data", "data warehouse",
    
    # Web Technologies
    "html", "css", "webpack", "npm", "yarn", "babel", "sass",
    
    # Tools & Other
    "power bi", "tableau", "looker", "docker compose", "terraform",
    "ansible", "jenkins", "sonarqube", "git flow"
}

# Certification Mapping with URLs
CERT_MAPPING = {
    "python": {
        "AZ-900": "https://learn.microsoft.com/en-us/certifications/azure-fundamentals/",
        "AZ-104": "https://learn.microsoft.com/en-us/certifications/azure-administrator/",
        "AZ-400": "https://learn.microsoft.com/en-us/certifications/devops-engineer-expert/"
    },
    "machine learning": {
        "AI-900": "https://learn.microsoft.com/en-us/certifications/azure-ai-fundamentals/",
        "DP-100": "https://learn.microsoft.com/en-us/certifications/data-scientist/"
    },
    "azure": {
        "AZ-900": "https://learn.microsoft.com/en-us/certifications/azure-fundamentals/",
        "AZ-104": "https://learn.microsoft.com/en-us/certifications/azure-administrator/",
        "AZ-305": "https://learn.microsoft.com/en-us/certifications/azure-solutions-architect-expert/",
        "AZ-204": "https://learn.microsoft.com/en-us/certifications/azure-developer/"
    },
    "data": {
        "DP-900": "https://learn.microsoft.com/en-us/certifications/azure-data-fundamentals/",
        "DP-200": "https://learn.microsoft.com/en-us/certifications/azure-data-engineer-associate/"
    },
    "docker": {
        "AZ-204": "https://learn.microsoft.com/en-us/certifications/azure-developer/",
        "AZ-500": "https://learn.microsoft.com/en-us/certifications/azure-security-engineer/"
    },
    "kubernetes": {
        "AZ-204": "https://learn.microsoft.com/en-us/certifications/azure-developer/"
    },
    "sql": {
        "AZ-900": "https://learn.microsoft.com/en-us/certifications/azure-fundamentals/",
        "DP-900": "https://learn.microsoft.com/en-us/certifications/azure-data-fundamentals/"
    },
    "devops": {
        "AZ-400": "https://learn.microsoft.com/en-us/certifications/devops-engineer-expert/"
    },
    "security": {
        "AZ-500": "https://learn.microsoft.com/en-us/certifications/azure-security-engineer/"
    }
}

# Azure Roles with Required Skills
AZURE_ROLES = {
    "Azure Developer": {
        "skills": ["csharp", "azure", "docker", "rest api", "sql"],
        "description": "Build cloud-native applications on Azure platform"
    },
    "Azure Data Engineer": {
        "skills": ["python", "sql", "azure data lake", "spark", "etl"],
        "description": "Design and manage data solutions on Azure"
    },
    "Azure AI Engineer": {
        "skills": ["python", "machine learning", "tensorflow", "azure cognitive services"],
        "description": "Build intelligent applications using Azure AI services"
    },
    "Azure Solutions Architect": {
        "skills": ["azure", "design", "architecture", "devops", "security"],
        "description": "Design comprehensive Azure solutions"
    },
    "Azure DevOps Engineer": {
        "skills": ["devops", "ci/cd", "docker", "kubernetes", "azure"],
        "description": "Implement and manage DevOps practices on Azure"
    }
}


# COMPREHENSIVE CSS STYLING

st.markdown(f"""
<style>
    /* ===== GLOBAL STYLES ===== */
    * {{
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }}
    
    body, .main {{
        background: {COLOR_BACKGROUND} !important;
        color: {COLOR_TEXT} !important;
    }}
    
    [data-testid="stAppViewContainer"] {{
        background: {COLOR_BACKGROUND} !important;
    }}
    
    [data-testid="stSidebar"] {{
        display: none !important;
    }}
    
    /* ===== HEADER SECTION ===== */
    .header-section {{
        background: linear-gradient(90deg, {COLOR_PRIMARY} 0%, {COLOR_SECONDARY} 100%) !important;
        padding: 15px 40px !important;
        display: flex !important;
        justify-content: space-between !important;
        align-items: center !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2) !important;
        margin: 0 !important;
        width: 100% !important;
        border-radius: 0 !important;
    }}
    
    .header-nav {{
        display: flex;
        align-items: center;
        gap: 15px;
    }}
    
    .hamburger {{
        font-size: 28px;
        color: white;
        cursor: pointer;
        padding: 5px 10px;
    }}
    
    .header-title {{
        color: white;
        font-size: 18px;
        font-weight: 700;
    }}
    
    .header-brand-section {{
        text-align: right;
    }}
    
    .header-brand {{
        color: white;
        font-size: 26px;
        font-weight: 800;
        margin: 0;
    }}
    
    .header-tagline {{
        color: rgba(255, 255, 255, 0.95);
        font-size: 12px;
        font-style: italic;
        margin: 0;
    }}
    
    /* ===== DROPDOWN MENU ===== */
    .dropdown-container {{
        background: white;
        border: 3px solid {COLOR_PRIMARY};
        border-radius: 8px;
        box-shadow: 0 6px 16px rgba(107, 44, 95, 0.25);
        margin-bottom: 20px;
        padding: 0;
        z-index: 9999;
    }}
    
    /* ===== MAIN CONTENT ===== */
    .content-wrapper {{
        padding: 0 40px 40px 40px;
    }}
    
    /* ===== CARDS ===== */
    .card {{
        background: white;
        padding: 25px;
        border-radius: 8px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
    }}
    
    .card-title {{
        color: {COLOR_PRIMARY};
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 20px;
        border-bottom: 3px solid {COLOR_PRIMARY};
        padding-bottom: 10px;
    }}
    
    /* ===== FORM ELEMENTS ===== */
    .form-label {{
        color: {COLOR_TEXT};
        font-weight: 700;
        font-size: 14px;
        margin-bottom: 10px;
        text-transform: uppercase;
        letter-spacing: 1px;
        display: block;
    }}
    
    input[type="text"],
    textarea,
    select {{
        background: white !important;
        color: black !important;
        border: 2px solid {COLOR_BORDER} !important;
        border-radius: 6px !important;
        padding: 10px 12px !important;
    }}
    
    input[type="text"]:focus,
    textarea:focus,
    select:focus {{
        border-color: {COLOR_PRIMARY} !important;
        outline: none !important;
    }}
    
    /* ===== BUTTONS ===== */
    .stButton > button {{
        background: linear-gradient(90deg, {COLOR_PRIMARY} 0%, {COLOR_SECONDARY} 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        padding: 12px 24px !important;
        border-radius: 6px !important;
        border: none !important;
        transition: all 0.3s !important;
        font-size: 15px !important;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-3px) !important;
        box-shadow: 0 6px 16px rgba(107, 44, 95, 0.4) !important;
    }}
    
    /* ===== PROGRESS BAR ===== */
    .stProgress > div > div > div > div {{
        background: linear-gradient(90deg, {COLOR_PRIMARY} 0%, {COLOR_SECONDARY} 100%) !important;
        height: 35px !important;
        border-radius: 10px !important;
    }}
    
    /* ===== SCORE DISPLAY ===== */
    .score-number {{
        font-size: 56px;
        font-weight: 800;
        color: {COLOR_PRIMARY};
        margin: 0;
    }}
    
    .score-text {{
        color: #666;
        font-size: 15px;
        margin-top: 10px;
    }}
    
    /* ===== SKILL ITEMS ===== */
    .skill-item {{
        color: {COLOR_TEXT};
        padding: 10px 0;
        border-bottom: 1px solid #eee;
        font-size: 14px;
    }}
    
    .skill-item:last-child {{
        border-bottom: none;
    }}
    
    /* ===== SKILL RANKING SECTION ===== */
    .ranking-section {{
        display: grid;
        grid-template-columns: 1fr 1fr 1fr;
        gap: 20px;
        margin-top: 20px;
    }}
    
    .ranking-column {{
        display: flex;
        flex-direction: column;
    }}
    
    /* Priority Titles */
    .ranking-title-high {{
        color: white;
        background: {COLOR_DANGER};
        padding: 10px;
        border-radius: 6px;
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 15px;
    }}
    
    .ranking-title-medium {{
        color: white;
        background: {COLOR_WARNING};
        padding: 10px;
        border-radius: 6px;
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 15px;
    }}
    
    .ranking-title-low {{
        color: white;
        background: {COLOR_SUCCESS};
        padding: 10px;
        border-radius: 6px;
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 15px;
    }}
    
    /* Skill Badges */
    .skill-badge-high {{
        background: {COLOR_DANGER};
        color: white;
        padding: 12px;
        border-radius: 6px;
        margin-bottom: 10px;
        font-weight: 600;
        font-size: 14px;
        border-left: 5px solid #8b0000;
    }}
    
    .skill-badge-medium {{
        background: {COLOR_WARNING};
        color: white;
        padding: 12px;
        border-radius: 6px;
        margin-bottom: 10px;
        font-weight: 600;
        font-size: 14px;
        border-left: 5px solid #1e40af;
    }}
    
    .skill-badge-low {{
        background: {COLOR_SUCCESS};
        color: white;
        padding: 12px;
        border-radius: 6px;
        margin-bottom: 10px;
        font-weight: 600;
        font-size: 14px;
        border-left: 5px solid #1b5e20;
    }}
    
    /* ===== ROADMAP ===== */
    .roadmap-step {{
        background: white;
        padding: 20px;
        border-radius: 8px;
        border-left: 5px solid {COLOR_PRIMARY};
        margin-bottom: 15px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
    }}
    
    .step-number {{
        background: {COLOR_PRIMARY};
        color: white;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        margin-bottom: 12px;
        font-size: 18px;
    }}
    
    .step-title {{
        color: {COLOR_PRIMARY};
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 8px;
    }}
    
    .step-desc {{
        color: #666;
        font-size: 14px;
        line-height: 1.6;
    }}
    
    /* ===== CERTIFICATIONS ===== */
    .cert-skill-group {{
        margin-bottom: 25px;
    }}
    
    .cert-skill-title {{
        color: {COLOR_PRIMARY};
        font-weight: 700;
        font-size: 16px;
        margin-bottom: 12px;
        text-transform: uppercase;
        letter-spacing: 1px;
        border-bottom: 2px solid {COLOR_PRIMARY};
        padding-bottom: 8px;
    }}
    
    .cert-item {{
        background: #f5f5f5;
        padding: 12px;
        border-radius: 6px;
        margin-bottom: 10px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-left: 4px solid {COLOR_PRIMARY};
    }}
    
    .cert-code {{
        font-weight: 700;
        color: {COLOR_TEXT};
    }}
    
    .cert-button {{
        display: inline-block;
        background: linear-gradient(90deg, {COLOR_PRIMARY} 0%, {COLOR_SECONDARY} 100%);
        color: white !important;
        padding: 8px 14px;
        border-radius: 4px;
        text-decoration: none !important;
        font-size: 12px;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.2s;
    }}
    
    .cert-button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 10px rgba(107, 44, 95, 0.3);
    }}
    
    /* ===== INSIGHTS ===== */
    .insight-card {{
        background: #f5f5f5;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 12px;
        border-left: 5px solid {COLOR_PRIMARY};
    }}
    
    .insight-text {{
        color: {COLOR_TEXT};
        font-size: 14px;
        line-height: 1.6;
    }}
    
    /* ===== UTILITY ===== */
    .mt-20 {{ margin-top: 20px; }}
    .mb-20 {{ margin-bottom: 20px; }}
    .text-center {{ text-align: center; }}
    
</style>
""", unsafe_allow_html=True)


# SESSION STATE INITIALIZATION


"""
Initialize all session state variables for the application.
This ensures persistent state across page reruns.
"""

if "current_page" not in st.session_state:
    st.session_state.current_page = "Home"

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "job_description" not in st.session_state:
    st.session_state.job_description = ""

if "role_name" not in st.session_state:
    st.session_state.role_name = ""

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

if "menu_open" not in st.session_state:
    st.session_state.menu_open = False

if "analysis_timestamp" not in st.session_state:
    st.session_state.analysis_timestamp = None

# ============================================================================
# AZURE API FUNCTIONS
# ============================================================================

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extract text content from a PDF file using PyPDF2.
    
    Args:
        pdf_file: Uploaded PDF file object
        
    Returns:
        str: Extracted text from all pages
    """
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        page_count = len(pdf_reader.pages)
        
        for page_num, page in enumerate(pdf_reader.pages, 1):
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        return text.strip() if text else ""
    except Exception as e:
        st.error(f"❌ PDF extraction error: {str(e)}")
        return ""

def extract_text_from_image(image_file) -> str:
    """
    Extract text from image using Azure Computer Vision OCR.
    Supports JPG and PNG formats.
    
    Args:
        image_file: Uploaded image file object
        
    Returns:
        str: Extracted text from image
    """
    try:
        image_bytes = image_file.read()
        headers = {
            "Ocp-Apim-Subscription-Key": VISION_KEY,
            "Content-Type": "application/octet-stream"
        }
        
        url = f"{VISION_ENDPOINT}/vision/v3.2/ocr"
        response = requests.post(url, headers=headers, data=image_bytes, timeout=10)
        
        if response.status_code != 200:
            st.error(f"❌ Vision API error: {response.status_code}")
            return ""
        
        data = response.json()
        text = ""
        for region in data.get("regions", []):
            for line in region.get("lines", []):
                words = [word["text"] for word in line["words"]]
                text += " ".join(words) + "\n"
        
        return text.strip() if text else ""
    except Exception as e:
        st.error(f"❌ Image processing error: {str(e)}")
        return ""

def extract_skills_from_text(text: str) -> List[str]:
    """
    Extract key phrases from text using Azure Language Service.
    
    Args:
        text: Input text to analyze
        
    Returns:
        List[str]: List of extracted key phrases
    """
    if not text or len(text) < 50:
        return []
    
    try:
        headers = {
            "Ocp-Apim-Subscription-Key": LANGUAGE_KEY,
            "Content-Type": "application/json"
        }
        
        # Truncate to API limit
        text_chunk = text[:5120]
        
        url = f"{LANGUAGE_ENDPOINT}/text/analytics/v3.1/keyPhrases"
        payload = {
            "documents": [
                {
                    "id": "1",
                    "language": "en",
                    "text": text_chunk
                }
            ]
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        
        if response.status_code != 200:
            st.warning(f"⚠️ Language API returned: {response.status_code}")
            return []
        
        data = response.json()
        phrases = data.get("documents", [{}])[0].get("keyPhrases", [])
        return phrases
    except Exception as e:
        st.warning(f"⚠️ Skill extraction error: {str(e)}")
        return []

# SKILL PROCESSING FUNCTIONS


def normalize_skills(phrases: List[str]) -> List[str]:
    """
    Normalize and filter skill phrases to technical skills only.
    
    Args:
        phrases: Raw key phrases from extraction
        
    Returns:
        List[str]: Filtered and normalized technical skills
    """
    normalized = set()
    generic_words = {"experience", "company", "team", "project", "time", 
                    "work", "skills", "knowledge", "proficiency", "responsibility"}
    
    for phrase in phrases:
        cleaned = phrase.lower().strip()
        
        # Skip generic terms
        if any(word in cleaned for word in generic_words):
            continue
        
        # Match against technical skills database
        for skill in TECHNICAL_SKILLS_DB:
            if skill in cleaned or cleaned in skill:
                normalized.add(skill)
                break
    
    return sorted(list(normalized))

def calculate_skill_match(resume_skills: List[str], job_skills: List[str]) -> Dict:
    """
    Calculate skill matching between resume and job requirements.
    
    Args:
        resume_skills: List of skills extracted from resume
        job_skills: List of skills required by job
        
    Returns:
        Dict: Matching statistics and analysis
    """
    resume_set = set(resume_skills)
    job_set = set(job_skills)
    
    matched = resume_set & job_set
    missing = job_set - resume_set
    extra = resume_set - job_set
    
    match_percentage = (len(matched) / len(job_set) * 100) if job_set else 0
    
    return {
        "matched": sorted(list(matched)),
        "missing": sorted(list(missing)),
        "extra": sorted(list(extra)),
        "percentage": match_percentage,
        "total_required": len(job_set),
        "matched_count": len(matched),
        "missing_count": len(missing)
    }

def rank_missing_skills(missing_skills: List[str], job_description: str) -> Tuple[List[str], List[str], List[str]]:
    """
    Rank missing skills by priority based on job description mentions.
    
    Args:
        missing_skills: List of skills the candidate doesn't have
        job_description: Full job description text
        
    Returns:
        Tuple: (high_priority, medium_priority, low_priority) skill lists
    """
    high_priority = []
    medium_priority = []
    low_priority = []
    
    job_desc_lower = job_description.lower()
    
    for skill in missing_skills:
        skill_lower = skill.lower()
        mention_count = job_desc_lower.count(skill_lower)
        
        if mention_count > 2:
            high_priority.append(skill)
        elif mention_count >= 1:
            medium_priority.append(skill)
        else:
            low_priority.append(skill)
    
    return high_priority, medium_priority, low_priority

def generate_resume_insights(match_score: float, missing_skills: List[str], 
                           resume_text: str) -> List[str]:
    """
    Generate actionable resume improvement insights.
    
    Args:
        match_score: Percentage skill match
        missing_skills: List of missing skills
        resume_text: Full resume text
        
    Returns:
        List[str]: List of insight recommendations
    """
    insights = []
    resume_lower = resume_text.lower()
    
    # Match score based insights
    if match_score < 50:
        insights.append(f"📊 Improve match from {int(match_score)}% → 75% by adding 2-3 core missing skills")
    elif match_score < 75:
        insights.append(f"📈 Increase alignment from {int(match_score)}% → 90% by mastering top 5 missing skills")
    else:
        insights.append(f"🎯 Maintain {int(match_score)}% with advanced certifications and projects")
    
    # Content analysis insights
    if "increased" not in resume_lower and "improved" not in resume_lower:
        insights.append("📊 Add quantifiable metrics: '40% performance improvement' or 'reduced costs by $50K'")
    
    if "deployed" not in resume_lower and "production" not in resume_lower:
        insights.append("☁️ Include cloud deployment: 'deployed solutions to Azure production environment'")
    
    if resume_lower.count("project") < 2:
        insights.append("🔧 Feature 2+ portfolio projects: demonstrate hands-on implementation skills")
    
    if "certified" not in resume_lower and "certification" not in resume_lower:
        insights.append("🏆 Add Azure certifications: 'AZ-204', 'AZ-900', or relevant credentials")
    
    return insights

def recommend_certifications(missing_skills: List[str]) -> Dict:
    """
    Recommend Microsoft Learn certifications based on missing skills.
    
    Args:
        missing_skills: List of skills to learn
        
    Returns:
        Dict: Skill to certification mapping with URLs
    """
    cert_recommendations = {}
    
    for skill in missing_skills[:5]:
        skill_lower = skill.lower()
        
        for key, cert_dict in CERT_MAPPING.items():
            if key in skill_lower or skill_lower in key:
                cert_recommendations[skill] = cert_dict
                break
    
    return cert_recommendations


# UI COMPONENTS


def render_header():
    """Render application header with brand and navigation."""
    st.markdown(f"""
    <div class="header-section">
        <div class="header-nav">
            <span class="header-title">🎯 Skill gap navigator</span>
        </div>
        <div class="header-brand-section">
            <div class="header-brand">{APP_NAME}</div>
            <div class="header-tagline"><i>{APP_TAGLINE}</i></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_navigation():
    """Render hamburger menu navigation."""
    col1, col2, col3 = st.columns([0.3, 1, 1])
    
    with col1:
        if st.button("☰ Menu", key="hamburger_btn", use_container_width=True):
            st.session_state.menu_open = not st.session_state.menu_open
    
    if st.session_state.menu_open:
        st.markdown('<div class="dropdown-container">', unsafe_allow_html=True)
        
        if st.button("🏠 Home", use_container_width=True, key="menu_home"):
            st.session_state.current_page = "Home"
            st.session_state.menu_open = False
            st.rerun()
        
        if st.button("📊 Analysis Overview", use_container_width=True, key="menu_analysis"):
            if st.session_state.analysis_results:
                st.session_state.current_page = "Analysis"
                st.session_state.menu_open = False
                st.rerun()
            else:
                st.warning("⚠️ Please analyze a profile first")
        
        if st.button("🎓 Learning Roadmap", use_container_width=True, key="menu_roadmap"):
            if st.session_state.analysis_results:
                st.session_state.current_page = "Roadmap"
                st.session_state.menu_open = False
                st.rerun()
            else:
                st.warning("⚠️ Please analyze a profile first")
        
        if st.button("💡 Resume Insights", use_container_width=True, key="menu_insights"):
            if st.session_state.analysis_results:
                st.session_state.current_page = "Insights"
                st.session_state.menu_open = False
                st.rerun()
            else:
                st.warning("⚠️ Please analyze a profile first")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)


# PAGE: HOME


def page_home():
    """Home page: Resume upload and job description input."""
    st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<label class="form-label">📄 Resume Upload</label>', unsafe_allow_html=True)
        resume_file = st.file_uploader("Drop your resume (PDF, JPG, PNG)", 
                                      type=["pdf", "jpg", "jpeg", "png"], 
                                      key="resume_upload")
        
        if resume_file:
            if resume_file.type == "application/pdf":
                st.session_state.resume_text = extract_text_from_pdf(resume_file)
            else:
                st.session_state.resume_text = extract_text_from_image(resume_file)
            
            if st.session_state.resume_text:
                word_count = len(st.session_state.resume_text.split())
                st.success(f"✅ Resume uploaded ({word_count} words)")
    
    with col2:
        st.markdown('<label class="form-label">📋 Job Description</label>', unsafe_allow_html=True)
        st.session_state.job_description = st.text_area(
            "Paste job description",
            height=100,
            key="job_desc",
            placeholder="Paste the job description text here..."
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown('<label class="form-label">🏢 Role / Designation</label>', unsafe_allow_html=True)
        role_options = ["Select Role"] + list(AZURE_ROLES.keys()) + ["Other"]
        selected_role = st.selectbox("Select role:", role_options, key="role_select")
        if selected_role not in ["Select Role"]:
            st.session_state.role_name = selected_role
    
    with col4:
        st.markdown('<label class="form-label">✏️ Or Enter Custom Role</label>', unsafe_allow_html=True)
        custom_role = st.text_input("Custom role name:", 
                                   key="custom_role", 
                                   placeholder="Enter role name")
        if custom_role:
            st.session_state.role_name = custom_role
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    col_center = st.columns([1, 2, 1])
    with col_center[1]:
        if st.button("🔍 ANALYZE PROFILE", use_container_width=True, key="analyze_btn"):
            if not st.session_state.resume_text or not st.session_state.job_description:
                st.error("❌ Please upload resume and paste job description")
            else:
                with st.spinner("🔄 Analyzing with Azure AI..."):
                    # Extract skills
                    resume_phrases = extract_skills_from_text(st.session_state.resume_text)
                    resume_skills = normalize_skills(resume_phrases)
                    
                    job_phrases = extract_skills_from_text(st.session_state.job_description)
                    job_skills = normalize_skills(job_phrases)
                    
                    if resume_skills and job_skills:
                        match_result = calculate_skill_match(resume_skills, job_skills)
                        high_p, med_p, low_p = rank_missing_skills(
                            match_result["missing"], 
                            st.session_state.job_description
                        )
                        insights = generate_resume_insights(
                            match_result["percentage"], 
                            match_result["missing"], 
                            st.session_state.resume_text
                        )
                        certs = recommend_certifications(match_result["missing"])
                        
                        st.session_state.analysis_results = {
                            "match": match_result,
                            "high_priority": high_p,
                            "medium_priority": med_p,
                            "low_priority": low_p,
                            "insights": insights,
                            "certs": certs,
                            "resume_skills": resume_skills,
                            "job_skills": job_skills
                        }
                        st.session_state.analysis_timestamp = datetime.now()
                        
                        st.success("✅ Analysis Complete! Navigate to other tabs to see results.")
                        st.balloons()
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error("❌ Could not extract skills. Ensure documents contain technical skills.")
    
    st.markdown('</div>', unsafe_allow_html=True)


# PAGE: ANALYSIS OVERVIEW


def page_analysis():
    """Analysis Overview page: Match score and skill ranking."""
    st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)
    
    results = st.session_state.analysis_results
    match = results["match"]
    
    # Match Score Section
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📊 Match Score Overview</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(f'<div class="score-number">{match["percentage"]:.0f}%</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="score-text">{match["matched_count"]}/{match["total_required"]} Skills Matched</div>', 
                   unsafe_allow_html=True)
    
    with col2:
        st.progress(match["percentage"] / 100)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Matching vs Missing Skills
    col_matched, col_missing = st.columns(2)
    
    with col_matched:
        st.markdown('<div class="card"><div class="card-title">✅ Matching Skills</div>', unsafe_allow_html=True)
        if match["matched"]:
            for skill in match["matched"]:
                st.markdown(f'<div class="skill-item">• {skill}</div>', unsafe_allow_html=True)
        else:
            st.info("No matching skills")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_missing:
        st.markdown('<div class="card"><div class="card-title">❌ Missing Skills</div>', unsafe_allow_html=True)
        if match["missing"]:
            for skill in match["missing"]:
                st.markdown(f'<div class="skill-item">• {skill}</div>', unsafe_allow_html=True)
        else:
            st.success("All skills matched!")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Skill Criticality Ranking
    st.markdown('<div class="card"><div class="card-title">🎯 Skill Criticality Ranking</div>', unsafe_allow_html=True)
    st.markdown('<div class="ranking-section">', unsafe_allow_html=True)
    
    col_high, col_med, col_low = st.columns(3)
    
    with col_high:
        st.markdown('<div class="ranking-title-high">🔴 High Priority</div>', unsafe_allow_html=True)
        if results["high_priority"]:
            for skill in results["high_priority"]:
                st.markdown(f'<div class="skill-badge-high">{skill}</div>', unsafe_allow_html=True)
        else:
            st.write("None")
    
    with col_med:
        st.markdown('<div class="ranking-title-medium">🟡 Medium Priority</div>', unsafe_allow_html=True)
        if results["medium_priority"]:
            for skill in results["medium_priority"]:
                st.markdown(f'<div class="skill-badge-medium">{skill}</div>', unsafe_allow_html=True)
        else:
            st.write("None")
    
    with col_low:
        st.markdown('<div class="ranking-title-low">🟢 Low Priority</div>', unsafe_allow_html=True)
        if results["low_priority"]:
            for skill in results["low_priority"]:
                st.markdown(f'<div class="skill-badge-low">{skill}</div>', unsafe_allow_html=True)
        else:
            st.write("None")
    
    st.markdown('</div></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# PAGE: LEARNING ROADMAP


def page_roadmap():
    """Learning Roadmap page: Certifications and learning steps."""
    st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)
    
    results = st.session_state.analysis_results
    
    # Certifications Section
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🏆 Microsoft Learn Certifications</div>', unsafe_allow_html=True)
    
    if results["certs"]:
        for skill, cert_dict in results["certs"].items():
            st.markdown(f'<div class="cert-skill-group"><div class="cert-skill-title">📚 {skill}</div>', 
                       unsafe_allow_html=True)
            
            for cert_code, cert_url in cert_dict.items():
                st.markdown(f"""
                <div class="cert-item">
                    <span class="cert-code">{cert_code}</span>
                    <a href="{cert_url}" target="_blank" class="cert-button">Learn More →</a>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No certifications needed")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Roadmap Steps
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📍 Your Learning Roadmap</div>', unsafe_allow_html=True)
    
    steps = [
        ("1", "Complete Learning Path", "Enroll in Microsoft Learn modules for foundational knowledge"),
        ("2", "Build Practical Competency", "Create hands-on projects using the skills you're learning"),
        ("3", "Hands-On Implementation", "Deploy solutions to Azure and demonstrate real-world application"),
        ("4", "Build Unique Projects", "Create 2-3 portfolio projects that showcase your expertise")
    ]
    
    for num, title, desc in steps:
        st.markdown(f"""
        <div class="roadmap-step">
            <div class="step-number">{num}</div>
            <div class="step-title">{title}</div>
            <div class="step-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# PAGE: RESUME INSIGHTS


def page_insights():
    """Resume Insights page: Actionable recommendations."""
    st.markdown('<div class="content-wrapper">', unsafe_allow_html=True)
    
    results = st.session_state.analysis_results
    
    st.markdown('<div class="card"><div class="card-title">💡 Resume Insights & Recommendations</div>', 
               unsafe_allow_html=True)
    
    if results["insights"]:
        for i, insight in enumerate(results["insights"], 1):
            st.markdown(f"""
            <div class="insight-card">
                <div class="insight-text">
                    <strong>{i}.</strong> {insight}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No insights available")
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# MAIN APPLICATION FLOW


# Render Header
render_header()

# Render Navigation
render_navigation()

# Page Routing
if st.session_state.current_page == "Home":
    page_home()
elif st.session_state.current_page == "Analysis" and st.session_state.analysis_results:
    page_analysis()
elif st.session_state.current_page == "Roadmap" and st.session_state.analysis_results:
    page_roadmap()
elif st.session_state.current_page == "Insights" and st.session_state.analysis_results:
    page_insights()
else:
    if st.session_state.current_page != "Home":
        st.warning("⚠️ Please analyze a profile from Home page first")

# END OF APPLICATION