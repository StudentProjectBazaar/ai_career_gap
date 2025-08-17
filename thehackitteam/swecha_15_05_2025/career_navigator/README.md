# 🧭 AI Career Navigator (MVP)

An AI-powered career pathway and skill gap navigator designed to help high school students discover their ideal career paths through personalized assessments and intelligent recommendations.

## 🎯 Project Overview

This MVP demonstrates a complete end-to-end career guidance system that:
- Takes user input via a 10-question assessment quiz
- Matches users to careers using a point-based scoring system based on the RIASEC model
- Displays personalized top 3 career recommendations with meaningful match scores
- Provides an intuitive, multi-page Streamlit web interface

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd career_navigator
   ```

2. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

## 📱 How to Use

### 1. Welcome Page
- Read the introduction and understand how the system works
- Navigate to the Assessment page using the sidebar

### 2. Assessment Page
- Answer 10 questions about your interests and preferences
- Each question has three options: Agree, Neutral, Disagree
- Be honest - there are no right or wrong answers
- Submit the form when you're done

### 3. Recommendations Page
- View your top 3 career matches with meaningful scores
- See match scores as percentages with visual progress bars
- Read detailed descriptions of each recommended career
- Understand why each career is a good fit for you

## 🏗️ Project Structure

```
career_navigator/
│
├── data/
│   ├── careers_clean.csv      # Career database with RIASEC scores
│   └── questions.json         # Assessment questions and scoring
│
├── modules/
│   └── recommender.py         # Core recommendation logic
│
├── pages/
│   ├── 1_📝_Assessment.py    # Assessment page
│   └── 2_🎯_Recommendations.py # Results page
│
├── app.py                     # Main welcome page
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## 🔬 Technical Details

### Recommendation Algorithm
The system uses a compatibility-based scoring approach based on the **RIASEC model**:
- **R** (Realistic): Practical, physical, hands-on problem solvers
- **I** (Investigative): Analytical, intellectual, scientific
- **A** (Artistic): Creative, original, independent

### Scoring System
1. **User Profile Calculation**: Converts user answers to RIASEC percentages
2. **Career Compatibility**: Calculates alignment between user profile and career requirements
3. **Weighted Scoring**: Combines R, I, A compatibility scores with appropriate weights
4. **Ranking**: Sorts careers by overall compatibility score

### Data Sources
- **Questions**: 10 carefully crafted questions covering different interest areas
- **Careers**: 20 diverse career options with detailed descriptions and RIASEC scores

## 🎨 Features

- **Responsive Design**: Works on desktop and mobile devices
- **Interactive UI**: Progress bars, expandable sections, and visual feedback
- **Session Management**: Remembers user responses across pages
- **Error Handling**: Graceful handling of edge cases and missing data
- **Modern Styling**: Clean, professional appearance with custom CSS
- **Meaningful Scores**: Realistic match percentages (30-90%) instead of uniform scores

## 🔧 Recent Fixes

### ✅ Issues Resolved:
- **Career titles displaying as numbers** - Fixed CSV loading and data parsing
- **All 100% match scores** - Implemented proper compatibility algorithm
- **Truncated descriptions** - Ensured complete career information display
- **Data loading errors** - Created clean, properly formatted CSV file

### 🚀 Improvements Made:
- **Better scoring algorithm** - More realistic and varied match percentages
- **Enhanced data validation** - Proper error handling and user feedback
- **Cleaner code structure** - Removed debug information and improved readability
- **Reliable data loading** - Fixed CSV parsing issues

## 🔧 Customization

### Adding New Questions
Edit `data/questions.json` to add, modify, or remove assessment questions. Each question should follow the existing format with RIASEC scoring.

### Adding New Careers
Edit `data/careers_clean.csv` to add new career options. Ensure each career has:
- A descriptive title
- A detailed description
- RIASEC scores (R, I, A values from 1-5)

### Modifying the Algorithm
The scoring logic in `modules/recommender.py` can be customized to:
- Adjust scoring weights for R, I, A dimensions
- Add new personality dimensions
- Implement more sophisticated matching algorithms

## 🚧 Future Enhancements

This MVP provides a solid foundation for future development:
- **Machine Learning Integration**: Replace rule-based scoring with ML models
- **Expanded Career Database**: Add more careers and detailed information
- **Skill Gap Analysis**: Identify skills needed for recommended careers
- **Educational Pathways**: Suggest courses and training programs
- **User Accounts**: Save assessment results and track progress over time

## 🤝 Contributing

This project was built for a hackathon and serves as a proof-of-concept. Feel free to:
- Fork the repository
- Submit issues and feature requests
- Contribute improvements and bug fixes
- Use as a starting point for your own career guidance projects

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with Streamlit for rapid web application development
- Inspired by career guidance challenges faced by high school students
- Designed for hackathon demonstration and learning purposes

---

**Happy Career Exploring! 🚀**
