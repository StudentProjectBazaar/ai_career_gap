import streamlit as st
import json
import os

def load_questions():
    """Load questions from the JSON file."""
    questions_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'questions.json')
    with open(questions_path, 'r') as f:
        return json.load(f)

def main():
    st.title("📝 Career Assessment")
    st.markdown("---")
    
    st.markdown("""
    Welcome to your career assessment! This short quiz will help us understand your interests, 
    skills, and preferences to recommend the best career paths for you.
    
    **Instructions:**
    - Read each statement carefully
    - Choose the option that best describes how you feel
    - Be honest - there are no right or wrong answers
    - Take your time to think about each question
    - **All questions are mandatory** - you must answer each one
    """)
    
    # Load questions
    questions = load_questions()
    
    # Create form for assessment
    with st.form("career_assessment"):
        st.subheader("Let's Begin Your Assessment!")
        
        user_answers = {}
        
        # Display each question
        for i, question in enumerate(questions, 1):
            st.markdown(f"**Question {i}:**")
            st.write(question['text'])
            
            # Create radio buttons for options with no default selection
            selected_option = st.radio(
                f"Select your answer for question {i}:",
                options=list(question['options'].keys()),
                key=f"q{i}",
                label_visibility="collapsed",
                index=None  # No default selection
            )
            
            # Store the answer (even if None)
            user_answers[question['id']] = selected_option
            
            st.markdown("---")
        
        # Submit button
        submitted = st.form_submit_button("🚀 Get My Career Recommendations!", 
                                       use_container_width=True)
    
    # Handle form submission outside the form
    if submitted:
        # Check if all questions are answered
        unanswered_questions = [q_id for q_id, answer in user_answers.items() if answer is None]
        
        if unanswered_questions:
            st.error(f"❌ Please answer all questions before submitting. You still need to answer: {len(unanswered_questions)} question(s).")
        else:
            # Store answers in session state
            st.session_state.user_answers = user_answers
            st.session_state.assessment_completed = True
            
            st.success("✅ Assessment completed successfully!")
            st.balloons()
            
            st.markdown("""
            **Great job!** You've completed your career assessment. 
            
            Click on **"🎯 Recommendations"** in the sidebar to see your personalized career matches!
            """)
            
            # Add a small delay and then redirect
            import time
            time.sleep(2)
            st.switch_page("pages/2_🎯_Recommendations.py")

if __name__ == "__main__":
    main()
