"""
Application Layer Package.

This layer contains use cases and application services that orchestrate
domain logic to fulfill business requirements.

Components:
- WorkoutRecommendationUseCase: Main use case for generating recommendations
- WorkoutPlanGenerator: Service for creating workout plans
- ReasoningExplainer: Service for explaining AI decisions
- PDFGenerator: Service for generating PDF reports

The application layer:
- Orchestrates domain objects
- Implements use cases
- Coordinates between layers
- Remains independent of UI and infrastructure details
"""

from .workout_recommendation_usecase import WorkoutRecommendationUseCase, RecommendationRequest, RecommendationResponse
from .workout_plan_generator import WorkoutPlanGenerator, PlanGenerationConfig
from .reasoning_explainer import ReasoningExplainer, Explanation, ExplanationType
from .pdf_generator import PDFGenerator, PDFReport, PDFSection

__all__ = [
    'WorkoutRecommendationUseCase',
    'RecommendationRequest',
    'RecommendationResponse',
    'WorkoutPlanGenerator',
    'PlanGenerationConfig',
    'ReasoningExplainer',
    'Explanation',
    'ExplanationType',
    'PDFGenerator',
    'PDFReport',
    'PDFSection',
]
