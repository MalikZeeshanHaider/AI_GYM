"""
Utility-Based Agent Implementation.

A utility-based agent selects actions that maximize expected utility, making
rational decisions by considering preferences over possible outcomes.

Function: action = argmax_a EU(a|percept, state)
         where EU = Expected Utility

Properties:
- Utility function represents preferences
- Handles conflicting goals gracefully
- Rational decision making under uncertainty
- Can balance trade-offs
- More sophisticated than goal-based

Use Case: Balancing multiple objectives, trade-off decisions, optimization.

Time Complexity: O(A * U) where A=actions, U=utility calculation
Space Complexity: O(A) for storing action utilities
"""

from typing import List, Dict, Any, Optional, Callable, Tuple
from dataclasses import dataclass
from datetime import datetime
import math

from .agent import Agent, AgentType, Percept, AgentAction
from ..models.state import State, FitnessGoal, ExperienceLevel
from ..models.action import Action, ActionType, Difficulty


@dataclass
class UtilityFunction:
    """
    Utility function for evaluating action outcomes.
    
    A utility function maps states (or state-action pairs) to real numbers
    representing the desirability of that state/outcome.
    
    Attributes:
        name: Function name
        weight: Weight/importance of this utility component
        evaluator: Function that calculates utility
        description: Human-readable description
    """
    name: str
    weight: float
    evaluator: Callable[[State, Action], float]
    description: str = ""
    
    def evaluate(self, state: State, action: Action) -> float:
        """
        Calculate utility for state-action pair.
        
        Args:
            state: Current state
            action: Action being evaluated
            
        Returns:
            Weighted utility value
            
        Time Complexity: O(1) to O(k) depending on evaluator
        Space Complexity: O(1)
        """
        raw_utility = self.evaluator(state, action)
        return self.weight * raw_utility


class UtilityBasedAgent(Agent):
    """
    Utility-Based Agent implementation.
    
    This agent makes decisions by maximizing expected utility. It considers
    multiple factors (objectives, constraints, preferences) and combines them
    into a single utility score for each possible action.
    
    Architecture:
    Percept → Update State → Generate Actions → Evaluate Utilities → Select Best Action
                                    ↓                    ↓
                            (probability of outcomes) (utility functions)
    
    Algorithm:
    1. Receive percept and update state
    2. Generate set of candidate actions
    3. For each action:
       a. Predict possible outcomes
       b. Calculate utility of each outcome
       c. Compute expected utility (weighted by probability)
    4. Select action with highest expected utility
    5. Return action with utility score
    
    Expected Utility:
    EU(a) = Σ P(s'|s,a) * U(s')
    where:
    - EU(a) = expected utility of action a
    - P(s'|s,a) = probability of reaching state s' from s by action a
    - U(s') = utility of state s'
    
    Advantages:
    - Rational decision making
    - Handles trade-offs naturally
    - Can balance multiple objectives
    - Works with uncertainty (probabilities)
    - Flexible preference representation
    
    Limitations:
    - Requires accurate utility function
    - Computationally expensive for many actions
    - Utility elicitation can be difficult
    - Assumes utilities are comparable
    
    Use Cases in Workout System:
    - Balance effectiveness vs. safety
    - Trade-off time vs. results
    - Consider injury risk vs. progress
    - Optimize for multiple goals simultaneously
    - Personalized preference optimization
    
    Time Complexity: O(A * U) per decision
    Space Complexity: O(A) for utility scores
    """
    
    def __init__(
        self,
        initial_state: State,
        available_actions: List[Action],
        name: str = "Utility-Based Agent"
    ):
        """
        Initialize utility-based agent.
        
        Args:
            initial_state: Initial state
            available_actions: Actions agent can use
            name: Agent name
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        super().__init__(AgentType.UTILITY_BASED, name)
        self._current_state = initial_state
        self._available_actions = available_actions
        self._utility_functions: List[UtilityFunction] = []
        self._action_utilities: Dict[str, float] = {}
        self._exploration_rate = 0.1  # 10% chance of exploring non-optimal action
    
    def add_utility_function(self, utility_func: UtilityFunction) -> None:
        """
        Add a utility function component.
        
        Args:
            utility_func: Utility function to add
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._utility_functions.append(utility_func)
    
    def perceive(self, percept: Percept) -> None:
        """
        Update state from percept.
        
        Args:
            percept: Current percept
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._current_state = percept.state
    
    def decide_action(self, percept: Percept) -> AgentAction:
        """
        Select action that maximizes expected utility.
        
        Process:
        1. Filter applicable actions
        2. Calculate utility for each action
        3. Select action with maximum utility
        4. Apply exploration (occasionally try suboptimal)
        
        Args:
            percept: Current percept
            
        Returns:
            Action with maximum expected utility
            
        Time Complexity: O(A * U) where A=actions, U=utility functions
        Space Complexity: O(A)
        """
        # Get applicable actions
        applicable_actions = [
            action for action in self._available_actions
            if action.is_applicable(self._current_state)
        ]
        
        if not applicable_actions:
            return self._generate_default_action("No applicable actions")
        
        # Calculate utility for each action
        action_utilities: List[Tuple[Action, float, Dict[str, float]]] = []
        
        for action in applicable_actions:
            total_utility, component_utilities = self._calculate_expected_utility(
                self._current_state,
                action,
                percept
            )
            action_utilities.append((action, total_utility, component_utilities))
            self._action_utilities[action.action_id] = total_utility
        
        # Sort by utility (highest first)
        action_utilities.sort(key=lambda x: x[1], reverse=True)
        
        # Exploration vs exploitation
        import random
        if random.random() < self._exploration_rate and len(action_utilities) > 1:
            # Explore: select random action from top 3
            selected_idx = random.randint(0, min(2, len(action_utilities) - 1))
            selected_action, utility, components = action_utilities[selected_idx]
            reasoning = f"Exploration: selected action with utility {utility:.3f}"
        else:
            # Exploit: select best action
            selected_action, utility, components = action_utilities[0]
            reasoning = f"Maximizing utility: {utility:.3f}"
        
        # Build detailed reasoning
        component_details = ", ".join(
            f"{name}: {value:.2f}" for name, value in components.items()
        )
        full_reasoning = f"{reasoning}. Components: {component_details}"
        
        return AgentAction(
            action=selected_action,
            confidence=self._calculate_confidence(utility, action_utilities),
            reasoning=full_reasoning,
            metadata={
                "agent_type": "utility_based",
                "total_utility": utility,
                "utility_components": components,
                "alternatives_evaluated": len(action_utilities),
                "exploration": random.random() < self._exploration_rate
            }
        )
    
    def _calculate_expected_utility(
        self,
        state: State,
        action: Action,
        percept: Percept
    ) -> Tuple[float, Dict[str, float]]:
        """
        Calculate expected utility of an action.
        
        EU(a) = Σ weight_i * utility_i(s, a)
        
        Args:
            state: Current state
            action: Action to evaluate
            percept: Current percept (for context)
            
        Returns:
            Tuple of (total utility, component utilities dict)
            
        Time Complexity: O(U) where U is number of utility functions
        Space Complexity: O(U)
        """
        total_utility = 0.0
        component_utilities = {}
        
        for utility_func in self._utility_functions:
            component_utility = utility_func.evaluate(state, action)
            total_utility += component_utility
            component_utilities[utility_func.name] = component_utility
        
        # Apply context-specific adjustments
        total_utility *= self._get_context_multiplier(percept, action)
        
        return total_utility, component_utilities
    
    def _get_context_multiplier(self, percept: Percept, action: Action) -> float:
        """
        Get context-based utility multiplier.
        
        Adjusts utility based on:
        - Energy level
        - Time availability
        - Equipment availability
        
        Args:
            percept: Current percept
            action: Action being evaluated
            
        Returns:
            Multiplier (0.0-1.5)
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        multiplier = 1.0
        
        # Energy level adjustment
        if action.difficulty == Difficulty.ADVANCED and percept.energy_level < 0.5:
            multiplier *= 0.7  # Penalize hard exercises when tired
        elif action.difficulty == Difficulty.BEGINNER and percept.energy_level > 0.8:
            multiplier *= 0.9  # Slightly penalize easy exercises when energetic
        
        # Time availability adjustment
        if action.duration_minutes > percept.time_available_minutes:
            multiplier *= 0.3  # Heavy penalty if not enough time
        
        # Equipment availability (if action requires equipment)
        # For now, assume all equipment available
        
        return multiplier
    
    def _calculate_confidence(
        self,
        selected_utility: float,
        all_utilities: List[Tuple[Action, float, Dict[str, float]]]
    ) -> float:
        """
        Calculate confidence in selected action.
        
        Higher confidence when:
        - Selected utility is much higher than alternatives
        - Utility functions agree (low variance)
        
        Args:
            selected_utility: Utility of selected action
            all_utilities: All action utilities
            
        Returns:
            Confidence score (0.0-1.0)
            
        Time Complexity: O(A)
        Space Complexity: O(1)
        """
        if len(all_utilities) <= 1:
            return 1.0
        
        # Calculate gap between best and second-best
        utilities = [u for _, u, _ in all_utilities]
        best = utilities[0]
        second_best = utilities[1] if len(utilities) > 1 else 0.0
        
        gap = best - second_best
        normalized_gap = min(1.0, gap / max(abs(best), 1.0))
        
        # Base confidence on gap
        confidence = 0.5 + 0.5 * normalized_gap
        
        return min(1.0, max(0.0, confidence))
    
    def _generate_default_action(self, reason: str) -> AgentAction:
        """Generate default action when no actions available."""
        from ..models.action import ActionType
        default_action = Action(
            action_id="rest_default",
            name="Rest",
            action_type=ActionType.REST,
            difficulty=Difficulty.BEGINNER,
            duration_minutes=10,
            description="Default rest action"
        )
        
        return AgentAction(
            action=default_action,
            confidence=0.3,
            reasoning=reason,
            metadata={"agent_type": "utility_based", "default": True}
        )
    
    @staticmethod
    def create_balanced_agent(
        initial_state: State,
        available_actions: List[Action]
    ) -> 'UtilityBasedAgent':
        """
        Create utility agent with balanced objective functions.
        
        Balances:
        - Effectiveness (progress toward goals)
        - Safety (injury risk, difficulty match)
        - Efficiency (time usage, energy expenditure)
        - Enjoyment (variety, preferences)
        
        Args:
            initial_state: Initial state
            available_actions: Available actions
            
        Returns:
            Configured UtilityBasedAgent
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        agent = UtilityBasedAgent(initial_state, available_actions, "Balanced Utility Agent")
        
        # Utility 1: Effectiveness (how well action achieves goal)
        def effectiveness_utility(state: State, action: Action) -> float:
            fitness_goal = state.fitness_goal.value if hasattr(state.fitness_goal, 'value') else str(state.fitness_goal)
            benefit = action.calculate_benefit(fitness_goal)
            return benefit / 100.0  # Normalize to 0-1 range
        
        agent.add_utility_function(UtilityFunction(
            name="effectiveness",
            weight=3.0,  # High weight - most important
            evaluator=effectiveness_utility,
            description="How effective the action is for achieving goals"
        ))
        
        # Utility 2: Safety (match difficulty to level, avoid injury)
        def safety_utility(state: State, action: Action) -> float:
            # Perfect match: 1.0, mismatches: lower
            level_match = {
                ExperienceLevel.BEGINNER: {Difficulty.BEGINNER: 1.0, Difficulty.INTERMEDIATE: 0.5, Difficulty.ADVANCED: 0.2},
                ExperienceLevel.INTERMEDIATE: {Difficulty.BEGINNER: 0.7, Difficulty.INTERMEDIATE: 1.0, Difficulty.ADVANCED: 0.6},
                ExperienceLevel.ADVANCED: {Difficulty.BEGINNER: 0.5, Difficulty.INTERMEDIATE: 0.8, Difficulty.ADVANCED: 1.0},
                ExperienceLevel.EXPERT: {Difficulty.BEGINNER: 0.4, Difficulty.INTERMEDIATE: 0.7, Difficulty.ADVANCED: 1.0}
            }
            
            match_score = level_match.get(state.experience_level, {}).get(action.difficulty, 0.5)
            
            # Penalty for injuries
            injury_penalty = 0.3 if state.injuries else 0.0
            
            return max(0.0, match_score - injury_penalty)
        
        agent.add_utility_function(UtilityFunction(
            name="safety",
            weight=2.5,  # Very important
            evaluator=safety_utility,
            description="Safety and appropriate difficulty"
        ))
        
        # Utility 3: Efficiency (time and energy optimization)
        def efficiency_utility(state: State, action: Action) -> float:
            # Prefer shorter, higher-intensity actions
            time_score = max(0.0, 1.0 - (action.duration_minutes / 60.0))
            benefit_per_minute = action.calculate_benefit(state) / max(action.estimated_duration, 1)
            return (time_score + min(benefit_per_minute / 10.0, 1.0)) / 2.0
        
        agent.add_utility_function(UtilityFunction(
            name="efficiency",
            weight=1.5,
            evaluator=efficiency_utility,
            description="Time and energy efficiency"
        ))
        
        # Utility 4: Variety (avoid repetition, promote balance)
        def variety_utility(state: State, action: Action) -> float:
            # Simple variety: prefer actions not recently used
            # (In full implementation, would track action history)
            return 0.7  # Baseline variety score
        
        agent.add_utility_function(UtilityFunction(
            name="variety",
            weight=1.0,
            evaluator=variety_utility,
            description="Exercise variety and balance"
        ))
        
        return agent
    
    def get_utility_summary(self) -> Dict[str, Any]:
        """
        Get summary of utility functions and recent utilities.
        
        Returns:
            Dictionary with utility information
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return {
            "utility_functions": len(self._utility_functions),
            "function_details": [
                {
                    "name": uf.name,
                    "weight": uf.weight,
                    "description": uf.description
                }
                for uf in self._utility_functions
            ],
            "recent_action_utilities": dict(list(self._action_utilities.items())[-10:]),
            "exploration_rate": self._exploration_rate
        }
    
    def __str__(self) -> str:
        """String representation."""
        return (
            f"UtilityBasedAgent(utilities={len(self._utility_functions)}, "
            f"actions_evaluated={len(self._action_utilities)})"
        )


# Example usage and testing
if __name__ == "__main__":
    print("Utility-Based Agent")
    print("===================")
    print()
    print("Properties:")
    print("- Maximizes expected utility")
    print("- Balances multiple objectives")
    print("- Rational decision making")
    print("- Handles trade-offs gracefully")
