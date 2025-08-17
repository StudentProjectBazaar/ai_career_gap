import streamlit as st

def main():
    # Page configuration
    st.set_page_config(
        page_title="AI Career Navigator",
        page_icon="🧭",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .feature-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        border-left: 5px solid #ffd700;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .feature-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    }
    
    .feature-box h4 {
        color: white;
        margin-bottom: 0.5rem;
    }
    
    .feature-box p {
        color: rgba(255, 255, 255, 0.9);
        margin: 0;
    }
    .cta-button {
        text-align: center;
        margin: 2rem 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main header
    st.markdown('<h1 class="main-header">🧭 AI Career Navigator</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Discover Your Perfect Career Path with AI-Powered Guidance</p>', unsafe_allow_html=True)
    
    # Introduction
    st.markdown("""
    ## 🎯 Welcome to Your Career Journey!
    
    Are you a high school student wondering what career path to pursue? 
    Our AI-powered Career Navigator is here to help you discover the perfect career match 
    based on your interests, skills, and personality!
    """)
    
    # Features section
    st.markdown("### ✨ What You'll Get")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-box">
            <h4>🔍 Personalized Assessment</h4>
            <p>Take our comprehensive 10-question assessment designed to understand your unique profile.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-box">
            <h4>🎯 Smart Recommendations</h4>
            <p>Get AI-powered career suggestions based on the RIASEC model and your responses.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-box">
            <h4>📊 Detailed Insights</h4>
            <p>See match scores, career descriptions, and understand why each path fits you.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # How it works
    st.markdown("### 🚀 How It Works")
    
    st.markdown("""
    1. **📝 Take the Assessment**: Answer 10 simple questions about your interests and preferences
    2. **🧠 AI Analysis**: Our system analyzes your responses using advanced career matching algorithms
    3. **🎯 Get Recommendations**: Receive your top 3 career matches with detailed explanations
    4. **💡 Explore & Learn**: Understand each career path and why it's a good fit for you
    """)
    
    # Call to action
    st.markdown('<div class="cta-button">', unsafe_allow_html=True)
    st.markdown("### Ready to Discover Your Career Path?")
    st.markdown("""
    Click on **"📝 Assessment"** in the sidebar to begin your journey!
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Additional information
    st.markdown("---")
    st.markdown("""
    ### 🔬 About Our Methodology
    
    Our career matching system is based on the **RIASEC model** (Realistic, Investigative, Artistic, Social, Enterprising, Conventional), 
    a well-established framework for understanding career interests and personality types. 
    
    We've carefully designed our assessment questions to capture your preferences across these dimensions 
    and match them with careers that align with your natural inclinations.
    
    ### 💻 Built for Hackathon Success
    
    This MVP demonstrates a complete end-to-end career guidance system using:
    - **Streamlit** for the web interface
    - **Python** for backend logic
    - **Pandas** for data processing
    - **JSON/CSV** for data storage
    """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p>🧭 AI Career Navigator - Helping Students Find Their Path Since 2025</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
