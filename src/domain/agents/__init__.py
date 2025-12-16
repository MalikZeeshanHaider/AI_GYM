"""
Intelligent Agents package for gym workout recommendation system.

This package implements various types of intelligent agents following
AI course concepts:
- Simple Reflex Agent: Rule-based reactions to percepts
- Model-Based Agent: Maintains internal state model
- Goal-Based Agent: Goal-oriented planning and decision making
- Utility-Based Agent: Maximizes utility function
- Learning Agent: Learns from experience to improve performance

Each agent type has different capabilities and use cases in the workout
recommendation system.
"""

from .agent import Agent, Percept, AgentAction
from .simple_reflex_agent import SimpleReflexAgent
from .model_based_agent import ModelBasedAgent
from .goal_based_agent import GoalBasedAgent
from .utility_based_agent import UtilityBasedAgent
from .learning_agent import LearningAgent

__all__ = [
    'Agent',
    'Percept',
    'AgentAction',
    'SimpleReflexAgent',
    'ModelBasedAgent',
    'GoalBasedAgent',
    'UtilityBasedAgent',
    'LearningAgent',
]
