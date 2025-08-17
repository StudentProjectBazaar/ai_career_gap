import pandas as pd
import json
import os

def load_questions():
    """Load questions from the JSON file."""
    try:
        questions_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'questions.json')
        with open(questions_path, 'r') as f:
            questions = json.load(f)
        return questions
    except Exception as e:
        print(f"Error loading questions: {e}")
        return []

def load_careers():
    """Load careers from the CSV file."""
    try:
        careers_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'careers_clean.csv')
        careers_df = pd.read_csv(careers_path)
        return careers_df
    except Exception as e:
        print(f"Error loading careers: {e}")
        return pd.DataFrame()

def get_recommendations(user_answers):
    """
    Calculate career recommendations based on user answers.
    
    Args:
        user_answers (dict): Dictionary with question IDs as keys and selected options as values
        
    Returns:
        list: List of top 3 career recommendations with match scores
    """
    # Load data
    questions = load_questions()
    careers_df = load_careers()
    
    if questions == [] or careers_df.empty:
        print("Failed to load assessment data. Please try again.")
        return []
    
    # Calculate user's RIASEC profile
    user_profile = {'R': 0, 'I': 0, 'A': 0}
    total_questions = len(user_answers)
    
    for question_id, selected_option in user_answers.items():
        question = next((q for q in questions if q['id'] == question_id), None)
        if question and selected_option in question['options']:
            option_scores = question['options'][selected_option]
            user_profile['R'] += option_scores['R']
            user_profile['I'] += option_scores['I']
            user_profile['A'] += option_scores['A']
    
    # Normalize user profile to percentages
    max_possible_per_question = 2  # Maximum score per question
    max_total = total_questions * max_possible_per_question
    
    user_profile['R'] = (user_profile['R'] / max_total) * 100
    user_profile['I'] = (user_profile['I'] / max_total) * 100
    user_profile['A'] = (user_profile['A'] / max_total) * 100
    
    # Calculate career compatibility scores
    career_scores = []
    
    for _, career in careers_df.iterrows():
        # Calculate compatibility for each RIASEC dimension
        r_compatibility = min(user_profile['R'], career['R'] * 20) / max(user_profile['R'], career['R'] * 20) * 100
        i_compatibility = min(user_profile['I'], career['I'] * 20) / max(user_profile['I'], career['I'] * 20) * 100
        a_compatibility = min(user_profile['A'], career['A'] * 20) / max(user_profile['A'], career['A'] * 20) * 100
        
        # Weight the compatibility scores (you can adjust these weights)
        weighted_score = (r_compatibility * 0.4 + i_compatibility * 0.4 + a_compatibility * 0.2)
        
        career_scores.append({
            'title': career['career_title'],
            'description': career['description'],
            'match_score': round(weighted_score, 1),
            'r_score': round(r_compatibility, 1),
            'i_score': round(i_compatibility, 1),
            'a_score': round(a_compatibility, 1)
        })
    
    # Sort by match score and return top 3
    sorted_careers = sorted(career_scores, key=lambda x: x['match_score'], reverse=True)
    
    return sorted_careers[:3]
