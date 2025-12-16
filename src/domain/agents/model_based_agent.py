"""
Model-Based Reflex Agent Implementation.

A model-based agent maintains an internal model of the world state and
uses it along with the current percept to make decisions.

Function: action = MODEL-BASED-REFLEX(percept, state, model, rules)

Properties:
- Maintains internal state representation
- Updates model based on percepts and actions
- Handles partial observability
- More capable than simple reflex
- Can track progress and history

Use Case: Tracking workout progress, user state evolution, adaptive planning.

Time Complexity: O(r + u) where r=rules, u=update complexity
Space Complexity: O(s + h) where s=state size, h=history size
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime

from .agent import Agent, AgentType, Percept, AgentAction
from ..models.state import State, ExperienceLevel, FitnessGoal
from ..models.action import Action, ActionType, Difficulty


@dataclass
class WorldModel:
    """
    Internal representation of the world state.
    
    The model maintains information about:
    - Current user state
    - State history and trends
    - Action effects observed
    - Environmental conditions
    
    Attributes:
        current_state: Current believed state
        state_history: Past states for trend analysis
        action_effects: Observed effects of actions
        confidence: Confidence in model accuracy (0.0-1.0)
        last_updated: When model was last updated
        metadata: Additional model information
    """
    current_state: State
    state_history: List[State] = field(default_factory=list)
    action_effects: Dict[str, Any] = field(default_factory=dict)
    confidence: float = 1.0
    last_updated: datetime = field(default_factory=datetime.now)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def update_state(self, new_state: State) -> None:
        """
        Update the model with a new state.
        
        Args:
            new_state: The new state to incorporate
            
        Time Complexity: O(1)
        Space Complexity: O(1) per update
        """
        self.state_history.append(self.current_state)
        self.current_state = new_state
        self.last_updated = datetime.now()
    
    def get_state_trend(self, attribute: str) -> str:
        """
        Analyze trend for a specific state attribute.
        
        Args:
            attribute: State attribute to analyze
            
        Returns:
            Trend description: "improving", "stable", "declining"
            
        Time Complexity: O(h) where h is history length
        Space Complexity: O(1)
        """
        if len(self.state_history) < 2:
            return "stable"
        
        # Simple trend analysis based on recent history
        recent_states = self.state_history[-5:]  # Last 5 states
        
        if attribute == "fitness_level":
            # Check if fitness is improving
            levels = [s.current_fitness_level for s in recent_states]
            if len(set(levels)) == 1:
                return "stable"
            # Simplified: check last vs first
            if recent_states[-1].current_fitness_level > recent_states[0].current_fitness_level:
                return "improving"
            return "declining"
        
        return "stable"


class ModelBasedAgent(Agent):
    """
    Model-Based Reflex Agent implementation.
    
    This agent maintains an internal model of the world and updates it based
    on percepts and the effects of actions. It can handle partial observability
    by maintaining state estimates.
    
    Architecture:
    Percept → Update State (Model) → Condition-Action Rules → Action
              ↑                                                   ↓
              └──────────────── Action Effects ────────────────────┘
    
    Algorithm:
    1. Receive percept from environment
    2. Update internal model based on percept and last action
    3. Use model to interpret current situation
    4. Apply rules considering both percept and model
    5. Select action and predict its effects
    6. Update model with predicted state
    
    Advantages:
    - Handles partial observability
    - Tracks state over time
    - Can detect trends and patterns
    - More context-aware than simple reflex
    
    Limitations:
    - No explicit goals or planning
    - Model accuracy depends on update rules
    - More complex than simple reflex
    - Still fundamentally reactive
    
    Use Cases in Workout System:
    - Track workout progress over sessions
    - Monitor fitness level changes
    - Adapt to user fatigue patterns
    - Remember equipment preferences
    - Detect overtraining or plateaus
    
    Time Complexity: O(r + u) per decision
    Space Complexity: O(s + h) for model and history
    """
    
    def __init__(self, initial_state: State, name: str = "Model-Based Agent"):
        """
        Initialize model-based agent.
        
        Args:
            initial_state: Initial state estimate
            name: Agent name
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        super().__init__(AgentType.MODEL_BASED, name)
        self._model = WorldModel(current_state=initial_state)
        self._last_action: Optional[Action] = None
        self._adaptation_enabled = True
        self._progress_threshold = 0.1  # Threshold for detecting significant progress
    
    @property
    def model(self) -> WorldModel:
        """Get the internal world model."""
        return self._model
    
    def perceive(self, percept: Percept) -> None:
        """
        Update internal model based on percept.
        
        This method:
        1. Incorporates new percept information
        2. Updates state estimate
        3. Records action effects if last action known
        4. Maintains state history
        
        Args:
            percept: Current percept
            
        Time Complexity: O(1)
        Space Complexity: O(1) per percept
        """
        # Update model with new state information
        self._model.update_state(percept.state)
        
        # Record effects of last action if available
        if self._last_action is not None and percept.previous_action_feedback:
            action_key = self._last_action.action_id
            self._model.action_effects[action_key] = percept.previous_action_feedback
        
        # Update environmental metadata
        self._model.metadata.update({
            "available_equipment": percept.available_equipment,
            "time_available": percept.time_available_minutes,
            "energy_level": percept.energy_level,
            "last_percept_time": percept.timestamp
        })
    
    def decide_action(self, percept: Percept) -> AgentAction:
        """
        Decide action using internal model and current percept.
        
        Decision factors:
        - Current state (from model)
        - State trends (improving/declining)
        - Percept information (time, energy, equipment)
        - Previous action effects
        - User goals and constraints
        
        Args:
            percept: Current percept
            
        Returns:
            AgentAction based on model and percept
            
        Time Complexity: O(1) with some model queries
        Space Complexity: O(1)
        """
        state = self._model.current_state
        reasoning_parts = []
        
        # Analyze state trends
        fitness_trend = self._model.get_state_trend("fitness_level")
        reasoning_parts.append(f"Fitness trend: {fitness_trend}")
        
        # Check for progress or stagnation
        if len(self._model.state_history) >= 3:
            recent_states = self._model.state_history[-3:]
            if all(s.current_fitness_level == state.current_fitness_level for s in recent_states):
                reasoning_parts.append("Plateau detected - may need intensity increase")
        
        # Adapt based on energy level and trends
        base_difficulty = self._map_experience_to_difficulty(state.experience_level)
        
        # Adjust difficulty based on model insights
        if fitness_trend == "improving" and percept.energy_level > 0.7:
            base_difficulty = self._increase_difficulty(base_difficulty)
            reasoning_parts.append("Progress detected - increasing difficulty")
        elif fitness_trend == "declining" or percept.energy_level < 0.5:
            base_difficulty = self._decrease_difficulty(base_difficulty)
            reasoning_parts.append("Need for recovery detected - decreasing difficulty")
        
        # Select action type based on goals
        action_type = self._select_action_type(state.fitness_goal)
        
        # Estimate duration based on available time and energy
        duration = min(
            percept.time_available_minutes,
            int(45 * percept.energy_level)  # Scale with energy
        )
        
        # Create action based on model-informed decision
        action = Action(
            action_id=f"model_based_{action_type.value.lower()}_{base_difficulty.value.lower()}",
            name=f"{action_type.value} Training",
            action_type=action_type,
            difficulty=base_difficulty,
            duration_minutes=duration,
            description=f"Model-based recommendation: {', '.join(reasoning_parts)}"
        )
        
        # Store this action for next update
        self._last_action = action
        
        # Calculate confidence based on model certainty
        confidence = self._calculate_confidence(percept)
        
        return AgentAction(
            action=action,
            confidence=confidence,
            reasoning="; ".join(reasoning_parts),
            metadata={
                "agent_type": "model_based",
                "fitness_trend": fitness_trend,
                "model_confidence": self._model.confidence,
                "state_history_size": len(self._model.state_history)
            }
        )
    
    def _map_experience_to_difficulty(self, level: ExperienceLevel) -> Difficulty:
        """Map experience level to difficulty."""
        mapping = {
            ExperienceLevel.BEGINNER: Difficulty.BEGINNER,
            ExperienceLevel.INTERMEDIATE: Difficulty.INTERMEDIATE,
            ExperienceLevel.ADVANCED: Difficulty.ADVANCED,
            ExperienceLevel.EXPERT: Difficulty.ADVANCED  # Cap at advanced
        }
        return mapping.get(level, Difficulty.INTERMEDIATE)
    
    def _increase_difficulty(self, current: Difficulty) -> Difficulty:
        """Increase difficulty by one level."""
        progression = [Difficulty.BEGINNER, Difficulty.INTERMEDIATE, Difficulty.ADVANCED]
        try:
            current_idx = progression.index(current)
            return progression[min(current_idx + 1, len(progression) - 1)]
        except ValueError:
            return current
    
    def _decrease_difficulty(self, current: Difficulty) -> Difficulty:
        """Decrease difficulty by one level."""
        progression = [Difficulty.BEGINNER, Difficulty.INTERMEDIATE, Difficulty.ADVANCED]
        try:
            current_idx = progression.index(current)
            return progression[max(current_idx - 1, 0)]
        except ValueError:
            return current
    
    def _select_action_type(self, goal: FitnessGoal) -> ActionType:
        """Select action type based on fitness goal."""
        goal_to_action = {
            FitnessGoal.WEIGHT_LOSS: ActionType.CARDIO,
            FitnessGoal.MUSCLE_GAIN: ActionType.STRENGTH,
            FitnessGoal.ENDURANCE: ActionType.CARDIO,
            FitnessGoal.FLEXIBILITY: ActionType.FLEXIBILITY,
            FitnessGoal.GENERAL_FITNESS: ActionType.STRENGTH,
            FitnessGoal.ATHLETIC_PERFORMANCE: ActionType.STRENGTH
        }
        return goal_to_action.get(goal, ActionType.STRENGTH)
    
    def _calculate_confidence(self, percept: Percept) -> float:
        """
        Calculate confidence in action recommendation.
        
        Factors:
        - Model confidence
        - Amount of historical data
        - Consistency of trends
        
        Args:
            percept: Current percept
            
        Returns:
            Confidence score (0.0-1.0)
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        base_confidence = self._model.confidence
        
        # Boost confidence with more history
        history_bonus = min(0.2, len(self._model.state_history) * 0.02)
        
        # Reduce confidence if energy very low (uncertain situation)
        energy_factor = 1.0 if percept.energy_level > 0.3 else 0.8
        
        return min(1.0, (base_confidence + history_bonus) * energy_factor)
    
    def get_model_summary(self) -> Dict[str, Any]:
        """
        Get summary of internal model state.
        
        Returns:
            Dictionary with model statistics
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return {
            "current_state": str(self._model.current_state),
            "state_history_size": len(self._model.state_history),
            "action_effects_tracked": len(self._model.action_effects),
            "model_confidence": self._model.confidence,
            "last_updated": self._model.last_updated.isoformat(),
            "fitness_trend": self._model.get_state_trend("fitness_level")
        }
    
    def reset(self) -> None:
        """
        Reset agent and clear model history.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        super().reset()
        # Keep current state but clear history
        current = self._model.current_state
        self._model = WorldModel(current_state=current)
        self._last_action = None
    
    def __str__(self) -> str:
        """String representation."""
        return (
            f"ModelBasedAgent(history={len(self._model.state_history)}, "
            f"confidence={self._model.confidence:.2f})"
        )


# Example usage and testing
if __name__ == "__main__":
    print("Model-Based Reflex Agent")
    print("========================")
    print()
    print("Properties:")
    print("- Maintains internal world model")
    print("- Tracks state history and trends")
    print("- Updates model with percepts")
    print("- Handles partial observability")
    print("- Adapts based on progress")
