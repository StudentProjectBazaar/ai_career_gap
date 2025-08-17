import streamlit as st
import sys
import os

# Add the modules directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'modules'))

from recommender import get_recommendations

def main():
    st.title("🎯 Your Career Recommendations")
    st.markdown("---")
    
    # Check if assessment has been completed
    if 'assessment_completed' not in st.session_state or not st.session_state.assessment_completed:
        st.warning("⚠️ Please complete the career assessment first!")
        st.markdown("""
        It looks like you haven't taken the assessment yet. 
        
        Please go to the **"📝 Assessment"** page in the sidebar to get started.
        """)
        
        # Add a button to go to assessment
        if st.button("📝 Take Assessment Now", use_container_width=True):
            st.switch_page("pages/1_📝_Assessment.py")
        return
    
    # Get user answers from session state
    user_answers = st.session_state.get('user_answers', {})
    
    if not user_answers:
        st.error("❌ No assessment data found. Please retake the assessment.")
        if st.button("📝 Retake Assessment", use_container_width=True):
            st.switch_page("pages/1_📝_Assessment.py")
        return
    
    # Show loading message
    with st.spinner("🔍 Analyzing your responses and finding the best career matches..."):
        # Get recommendations
        recommendations = get_recommendations(user_answers)
    
    # Validate recommendations
    if not recommendations:
        st.error("❌ Unable to generate recommendations. Please try again.")
        if st.button("📝 Retake Assessment", use_container_width=True):
            st.switch_page("pages/1_📝_Assessment.py")
        return
    
    # Validate that we have proper career data
    for i, career in enumerate(recommendations):
        if not career.get('title') or not career.get('description') or 'match_score' not in career:
            st.error(f"❌ Invalid career data at position {i}: {career}")
            if st.button("📝 Retake Assessment", use_container_width=True):
                st.switch_page("pages/1_📝_Assessment.py")
            return
    
    st.success("✨ Here are your top 3 career matches!")
    st.markdown("---")
    
    # Display recommendations
    for i, career in enumerate(recommendations, 1):
        with st.expander(f"🥇 #{i}: {career['title']}", expanded=True):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**{career['title']}**")
                st.write(career['description'])
                
                # Show match score
                st.markdown(f"**Match Score: {career['match_score']:.1f}%**")
                
                # Show detailed scores if available
                if 'r_score' in career:
                    st.markdown(f"*Realistic: {career['r_score']:.1f}% | Investigative: {career['i_score']:.1f}% | Artistic: {career['a_score']:.1f}%*")
                
            with col2:
                # Progress bar for match score
                st.progress(career['match_score'] / 100)
                
                # Color-coded score indicator
                if career['match_score'] >= 80:
                    st.markdown("🟢 **Excellent Match**")
                elif career['match_score'] >= 60:
                    st.markdown("🟡 **Good Match**")
                else:
                    st.markdown("🔴 **Moderate Match**")
    
    st.markdown("---")
    
    # Additional information
    st.markdown("""
    ### 💡 Understanding Your Results
    
    **Match Score:** This percentage shows how well your interests and preferences align with each career path.
    
    - **80%+**: Excellent match - This career strongly aligns with your profile
    - **60-79%**: Good match - This career has good alignment with your interests
    - **Below 60%**: Moderate match - This career has some alignment but may not be the best fit
    
    ### 🔄 Want to Try Again?
    
    If you'd like to retake the assessment or explore different options, you can always go back to the Assessment page.
    """)
    
    # Action buttons
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📝 Retake Assessment", use_container_width=True):
            # Clear session state and redirect
            for key in ['user_answers', 'assessment_completed']:
                if key in st.session_state:
                    del st.session_state[key]
            st.switch_page("pages/1_📝_Assessment.py")
    
    with col2:
        if st.button("🏠 Back to Home", use_container_width=True):
            st.switch_page("app.py")

if __name__ == "__main__":
    main()
