
# MatchMint MLX 🎯

**Microsoft Learn Experience - AI-Powered Resume Skill Gap & Career Alignment Platform**

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.32-red.svg)
![Azure](https://img.shields.io/badge/azure-cognitive--services-0078d4.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-production--ready-success.svg)

## 📌 Overview

MatchMint MLX is an intelligent career intelligence platform that analyzes your resume against job descriptions using Azure AI services. It provides skill gap analysis, learning roadmaps, and personalized career recommendations to help you land your dream role.

### ✨ Key Features

- 📄 **Resume Analysis** - Upload PDF/JPG/PNG and extract skills automatically
- 🔍 **Job Matching** - Compare resume skills against job requirements
- 📊 **Skill Ranking** - Prioritize missing skills (High/Medium/Low)
- 🎓 **Learning Roadmap** - Get personalized 4-step learning paths
- 🏆 **Certifications** - Discover relevant Microsoft Learn certifications
- 💡 **Career Insights** - Receive actionable resume improvement tips
- 🎨 **Professional UI** - Beautiful purple/maroon themed interface
- ☁️ **Azure Integration** - Powered by Azure Language & Vision services

---

## 📋 Usage

### Step-by-Step

1. **Home Screen**
   - Upload resume (PDF/JPG/PNG)
   - Paste job description
   - Select or enter role name
   - Click "ANALYZE PROFILE"

2. **Analysis Overview**
   - View match score with progress bar
   - See matched and missing skills
   - Check skill criticality ranking

3. **Learning Roadmap**
   - Browse Microsoft Learn certifications with direct links
   - Follow 4-step personalized learning path
   - Track your progress

4. **Resume Insights**
   - Get specific improvement recommendations
   - Understand what to add to your resume
   - Learn from AI-driven analysis

---

## 🏗️ Architecture

```
MatchMint MLX
├── Text Extraction Layer (PDF/Image)
│   ├── PyPDF2 (PDF processing)
│   └── Azure Vision (OCR)
│
├── NLP Processing Layer
│   └── Azure Language Service (Skill extraction)
│
├── Analysis Engine
│   ├── Skill matching algorithm
│   ├── Priority ranking
│   └── Match scoring
│
├── Intelligence Layer
│   ├── Resume insights generation
│   ├── Certification recommendations
│   └── Learning roadmap creation
│
└── UI Layer (Streamlit)
    ├── 4-page navigation system
    ├── Hamburger menu
    └── Professional gradient styling
```

---

## 🔧 Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Frontend | Streamlit 1.32 | Web UI |
| Backend | Python 3.9+ | Core logic |
| NLP | Azure Language API | Skill extraction |
| Vision | Azure Vision API | OCR processing |
| PDF | PyPDF2 | Document parsing |
| Styling | Custom CSS | Purple/maroon theme |

---

## 📊 Features in Detail

### 1. Resume Upload (Feature 1)
- Accept PDF, JPG, PNG formats
- Automatic text extraction using PyPDF2 (PDF) and Azure Vision (images)
- Word count tracking

### 2. Skill Extraction (Features 2-3)
- Azure Language Service key phrase extraction
- Technical skill filtering using curated database
- Normalization and deduplication

### 3. Skill Matching (Features 4-5)
- Set-based intersection algorithm
- Percentage match calculation
- Visual progress bar and pie chart

### 4. Priority Ranking (Feature 6)
- Top 5 missing skills identified
- Priority classification (High/Medium/Low)
- Based on job description mention frequency

### 5. Azure Role Alignment (Feature 7)
- 5 predefined Azure roles
- Coverage scoring for each role
- Missing skill identification per role

### 6. Resume Insights (Feature 8)
- Conditional recommendations based on match score
- Content analysis (metrics, deployments, projects, certifications)
- Specific improvement suggestions

### 7. Certifications (Feature 9)
- 8+ Azure certification mappings
- Direct links to Microsoft Learn
- Skill-to-certification matching

### 8. Learning Roadmap (Feature 10)
- 4-step progression model
- Dynamic based on missing skills
- Time estimates included

### 9. Clean Architecture (Feature 11)
- 10+ utility functions
- Type hints throughout
- Comprehensive docstrings
- Modular design

### 10. Professional UI (Feature 12)
- Purple/maroon gradient theme
- Hamburger navigation menu
- 4-page layout system
- Responsive grid design

---

## 🔐 Security

- ✅ No hardcoded credentials
- ✅ Environment variables for all secrets
- ✅ Input validation throughout
- ✅ Error handling on all API calls
- ✅ Never logs sensitive data


## 📈 Performance

| Operation | Time |
|-----------|------|
| App startup | < 2 seconds |
| Resume upload | < 1 second |
| Image OCR | 2-5 seconds |
| Skill extraction | 1-2 seconds |
| Full analysis | < 5 seconds |

---

## 🐛 Troubleshooting

**Error: "Azure credentials not found"**
- Ensure `.env` file exists in project root
- Verify all 4 credentials are present
- Restart terminal/application

**Error: "Module not found"**
- Run: `pip install -r requirements.txt`

**Error: "Vision API 401"**
- Check VISION_KEY and VISION_ENDPOINT
- Keys may need to be regenerated

**Skills not extracting?**
- Ensure document has technical skills
- Try with sample resume
- Check Azure quota limits

---

## 📦 Dependencies

```
streamlit==1.32.0
requests==2.31.0
PyPDF2==4.0.1
Pillow==10.1.0
matplotlib==3.8.2
python-dotenv==1.0.0
```

Install all: `pip install -r requirements.txt`

---

## 🎯 Azure Setup

### Create Language Service
1. Azure Portal → Create Resource → Language
2. Copy Key and Endpoint
3. Set as LANGUAGE_KEY and LANGUAGE_ENDPOINT

### Create Vision Service
1. Azure Portal → Create Resource → Computer Vision
2. Copy Key and Endpoint
3. Set as VISION_KEY and VISION_ENDPOINT

---

## 💡 Use Cases

- 🎓 **Career Development** - Identify skill gaps for target roles
- 💼 **Job Hunting** - Tailor resume for specific positions
- 📖 **Learning Path** - Plan structured skill development
- 🏆 **Certification Planning** - Know which certifications to pursue
- 👔 **Interview Prep** - Understand what skills to highlight

---

## 🎉 Features Checklist

- ✅ Resume upload (PDF/JPG/PNG)
- ✅ Skill extraction (Azure Language)
- ✅ Skill normalization
- ✅ Skill matching algorithm
- ✅ Match score visualization
- ✅ Missing skill ranking
- ✅ Azure role alignment
- ✅ Resume insights
- ✅ Certification recommendations
- ✅ Learning roadmap

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

MIT License 

---

## 👨‍💻 Author

Mrittika Srinivasan

---



<div align="center">

Made with ❤️ for career growth

</div>
