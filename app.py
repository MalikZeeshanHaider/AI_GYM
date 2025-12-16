"""
AI Gym Workout Recommendation System - Streamlit Application

This is the main entry point for the web application.
It provides an interactive UI for generating personalized workout recommendations
using advanced AI algorithms.

Features:
- User profile input form
- Real-time workout generation
- AI reasoning explanations
- PDF report download
- Interactive visualizations
- Responsive design

To run:
    streamlit run app.py

Author: AI Gym System
Date: December 2025
"""

import streamlit as st
import sys
from pathlib import Path

# Add src directory to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from src.presentation.ui_components import (
    render_header,
    render_user_input_form,
    render_workout_plan,
    render_reasoning_explanations,
    render_pdf_download,
    render_footer
)
from src.presentation.ui_state import init_session_state, get_session_state, update_session_state
from src.infrastructure.data.data_loader import DataLoader
from src.application.workout_recommendation_usecase import (
    WorkoutRecommendationUseCase,
    RecommendationRequest,
    RecommendationStrategy
)
from src.application.workout_plan_generator import PlanGenerationConfig, GenerationAlgorithm
from src.application.reasoning_explainer import ReasoningExplainer, DetailLevel
from src.application.pdf_generator import PDFGenerator, PDFStyle


# Page configuration
st.set_page_config(
    page_title="AI Gym Workout Recommender",
    page_icon="💪",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_custom_css():
    """Load custom CSS styling."""
    from src.presentation.custom_css import load_custom_css as load_css
    load_css()


def main():
    """Main application function."""
    
    # Load custom CSS
    load_custom_css()
    
    # Initialize session state
    init_session_state()
    
    # Render header
    render_header()
    
    # Sidebar for settings
    with st.sidebar:
        st.title("⚙️ Settings")
        
        st.markdown("---")
        
        # Algorithm selection
        st.subheader("Generation Algorithm")
        algorithm = st.selectbox(
            "Plan Generation Algorithm",
            options=[algo.value for algo in GenerationAlgorithm],
            format_func=lambda x: x.replace("_", " ").title(),
            help="Choose how the workout plan should be generated"
        )
        
        st.markdown("---")
        
        # Strategy selection
        st.subheader("Recommendation Strategy")
        strategy = st.selectbox(
            "AI Strategy",
            options=[s.value for s in RecommendationStrategy],
            format_func=lambda x: x.replace("_", " ").title(),
            help="Choose the AI reasoning strategy"
        )
        
        st.markdown("---")
        
        # Explanation detail
        st.subheader("Explanation Detail")
        detail_level = st.select_slider(
            "Detail Level",
            options=[d.value for d in DetailLevel],
            value=DetailLevel.SUMMARY.value,
            help="How detailed should the explanations be?"
        )
        
        st.markdown("---")
        
        # PDF Style
        st.subheader("Report Style")
        pdf_style = st.selectbox(
            "PDF Style",
            options=[s.value for s in PDFStyle],
            format_func=lambda x: x.replace("_", " ").title(),
            help="Choose the PDF report style"
        )
        
        st.markdown("---")
        
        # About section
        with st.expander("ℹ️ About"):
            st.markdown("""
            **AI Gym Workout Recommender**
            
            This system uses advanced AI techniques:
            - 🧠 Intelligent Agents
            - 🔍 Search Algorithms (A*, BFS, DFS)
            - 📊 Deductive & Inductive Reasoning
            - 🎲 Probabilistic Analysis
            - 🎯 Multi-objective Optimization
            
            Built with:
            - Python 3.10+
            - Streamlit
            - Advanced AI Algorithms
            """)
    
    # Main content area
    col1, col2 = st.columns([2, 3])
    
    with col1:
        st.markdown("### 👤 Your Profile")
        
        # Render user input form (returns data when form is submitted)
        user_input = render_user_input_form()
        
        # Process when form is submitted
        if user_input:
            with st.spinner("🔄 Generating your personalized workout plan..."):
                try:
                    # Initialize services
                    data_loader = DataLoader()
                    use_case = WorkoutRecommendationUseCase(data_loader)
                    explainer = ReasoningExplainer()
                    pdf_gen = PDFGenerator()
                    
                    # Create request
                    request = RecommendationRequest(
                        current_state=user_input['state'],
                        available_time=user_input['time'],
                        available_equipment=user_input['equipment'],
                        preferences=user_input.get('preferences', {}),
                        strategy=RecommendationStrategy(strategy),
                        max_exercises=user_input.get('max_exercises', 6)
                    )
                    
                    # Execute use case
                    response = use_case.execute(request)
                    
                    # Generate explanations
                    explanations = explainer.create_comprehensive_explanation(
                        workout_plan=response.workout_plan,
                        success_probability=response.success_probability,
                        detail_level=DetailLevel(detail_level)
                    )
                    
                    # Generate PDF report
                    pdf_report = pdf_gen.create_workout_report(
                        workout_plan=response.workout_plan,
                        user_state=user_input['state'],
                        explanations=explanations,
                        safety_warnings=response.safety_warnings,
                        success_probability=response.success_probability,
                        style=PDFStyle(pdf_style)
                    )
                    
                    # Store in session state
                    update_session_state({
                        'response': response,
                        'explanations': explanations,
                        'pdf_report': pdf_report,
                        'pdf_generator': pdf_gen
                    })
                    
                    st.success("✅ Workout plan generated successfully!")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"❌ Error generating workout plan: {str(e)}")
                    st.exception(e)
    
    with col2:
        st.markdown("### 💪 Your Workout Plan")
        
        # Display results if available
        session_state = get_session_state()
        
        if session_state.get('response'):
            response = session_state['response']
            explanations = session_state.get('explanations', [])
            pdf_report = session_state.get('pdf_report')
            pdf_generator = session_state.get('pdf_generator')
            
            # Render workout plan
            render_workout_plan(response)
            
            # Render explanations
            st.markdown("---")
            render_reasoning_explanations(explanations)
            
            # Render PDF download
            st.markdown("---")
            if pdf_report and pdf_generator:
                render_pdf_download(pdf_report, pdf_generator)
        else:
            # Empty state
            st.info("""
            👈 Fill out your profile on the left and click "Generate Workout Plan" to get started!
            
            Our AI system will:
            1. 🔍 Analyze your fitness profile
            2. 🧠 Apply intelligent reasoning
            3. 🎯 Search for optimal exercises
            4. 💪 Generate a personalized plan
            5. 📊 Explain the AI decisions
            """)
    
    # Render footer
    render_footer()


if __name__ == "__main__":
    main()
