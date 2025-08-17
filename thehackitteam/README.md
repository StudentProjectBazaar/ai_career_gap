# AI-Powered Career Pathway & Skill Gap Navigator

## 📌 Overview
The **AI-Powered Career Pathway & Skill Gap Navigator** is a career guidance platform for **high school students**.  
It uses an **MCQ-based quiz** to analyze a student’s interests and aptitudes, then recommends **3 related engineering domains** along with:
- Career path details
- Skill gap analysis
- **Step-by-step learning roadmap** for each recommended skill/domain
- Curated YouTube videos & notes
- An AI chatbot to guide navigation

The aim is to help students make informed career choices and prepare them with **clear action plans** for success.

---

## 🎯 Problem Statement
Students often lack **personalized, data-driven career guidance** and **clear roadmaps** to reach their goals. This results in:
- Wrong career choices
- Switching majors in college
- A wide skill gap between graduates and industry requirements

Our platform solves this by:
- Matching student strengths to industry needs
- Providing a **personalized roadmap** for each chosen career/skill

---

## 🎯 Target Audience
- **Primary**: High school students (Grades 9–12) interested in engineering careers
- **Secondary**: Teachers, career counselors, and parents

---

## 📈 Audience Acquisition Strategy
We will reach our target audience through:
1. **School Partnerships** – Organizing career guidance sessions
2. **Social Media Campaigns** – Instagram reels, LinkedIn posts, YouTube shorts
3. **Webinars & Workshops** – Both online and offline
4. **Career Fairs** – QR code distribution
5. **Word of Mouth** – Student communities and referrals

---

## 🛠 How It Works
1. **Sign Up** – Student enters basic details
2. **MCQ Career Assessment** – Quick quiz to capture interests & skills
3. **Domain Recommendations** – Top 3 engineering domains displayed
4. **Career Path Details** – Job roles, skills, growth opportunities
5. **Skill Roadmap** – Step-by-step plan for mastering skills  
   Example: For **DSA**, roadmap could be:  
   - Step 1: Learn programming basics  
   - Step 2: Understand time complexity  
   - Step 3: Arrays, Strings, Linked Lists  
   - Step 4: Stacks, Queues, Trees, Graphs  
   - Step 5: Problem-solving practice  
   - Step 6: Participate in coding contests  
6. **Learning Resources** – YouTube video links and PDF notes for each step
7. **AI Chatbot** – Guides students and answers queries
8. **Progress Tracking** – Monitor completed steps in roadmap

---

## 🚀 Features
- **MCQ-based Career Assessment**
- **Top 3 Engineering Domain Recommendations**
- **Career Path Visualization**
- **Skill Gap Analysis**
- **Personalized Learning Roadmaps**
- **YouTube Video & Notes Integration**
- **AI Chatbot Assistance**
- **Progress Tracking Dashboard**

---

## 🛠 Tech Stack
**Frontend:**
- Streamlit (Python-based UI)

**Backend:**
- Python (core logic)
- pandas (data processing)
- Custom Python modules
- JSON for structured data handling

**Data Storage:**
- CSV files (MCQ data, results)
- JSON files (career mapping, resources, roadmaps)

**Dependency Management:**
- `requirements.txt`

**Development & Deployment:**
- VS Code & Cursor
- Streamlit Cloud

---

## 📋 Requirements to Build
- MCQ dataset for aptitude & interest analysis
- Career mapping dataset
- Roadmap dataset for each domain/skill
- YouTube links & notes for each roadmap step
- AI chatbot framework (custom Python module or API)
- CSV/JSON data structure for storage
- Streamlit UI pages for quiz, results, and chatbot
- Deployment setup for Streamlit Cloud

---

## 👥 Team & Roles
| Name | Role | Responsibilities |
|------|------|------------------|
| Aryani | Project Manager & Backend Lead | Handles backend logic, MCQ processing, and API integration |
| Apasna | AI Engineer | Builds recommendation algorithm, chatbot logic, and skill gap analysis |
| Bushra, Abhi | Streamlit UI Developer | Designs UI and integrates backend with Streamlit |
| Pramodita | Data Curator | Prepares MCQs, career mapping data, roadmaps, and resource links |
| Bushra, Abhi | QA & Deployment Engineer | Tests the application and deploys on Streamlit Cloud |

---

## 📂 Project Structure

```plaintext
career-pathway-navigator/
│
├── app.py                  # Main Streamlit app entry point
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── data/
│   ├── mcq_questions.csv    # MCQ dataset for quiz
│   ├── career_mapping.json  # Mapping from quiz results to domains
│   ├── roadmaps.json        # Skill roadmaps for each domain
│   ├── resources.json       # YouTube links and notes
│   └── sample_results.csv   # Example quiz results
│
├── modules/
│   ├── quiz_processor.py    # Logic for processing MCQ responses
│   ├── recommender.py       # Domain recommendation algorithm
│   ├── roadmap_generator.py # Generates step-by-step learning roadmap
│   ├── chatbot.py           # AI chatbot logic
│   └── utils.py             # Helper functions
│
├── pages/
│   ├── 1_Quiz.py            # MCQ quiz page
│   ├── 2_Recommendations.py # Shows recommended domains
│   ├── 3_Roadmap.py         # Displays career roadmaps
│   └── 4_Chatbot.py         # Chatbot interaction page
│
└── assets/
    ├── styles.css           # Optional custom styling
    ├── logo.png             # App logo
    └── notes/               # PDF notes for learning resources
