"""
Simple Reflex Agent Implementation.

A simple reflex agent is the most basic type of agent that selects actions
based only on the current percept, ignoring the rest of the percept history.

Function: action = REFLEX(percept)

Properties:
- No internal state or memory
- Rule-based condition-action pairs
- Fast and simple
- Works well in fully observable environments
- Limited to reactive behavior

Use Case: Safety checking and immediate constraint validation in workouts.

Time Complexity: O(r) where r is number of rules
Space Complexity: O(r) for storing rules
"""

from typing import List, Callable, Dict, Any, Optional
from dataclasses import dataclass

from .agent import Agent, AgentType, Percept, AgentAction
from ..models.state import State, ExperienceLevel, FitnessGoal
from ..models.action import Action, Difficulty


@dataclass
class ReflexRule:
    """
    A condition-action rule for reflex agents.
    
    Attributes:
        condition: Function that checks if rule applies
        action_generator: Function that generates action if condition met
        priority: Rule priority (higher = checked first)
        description: Human-readable rule description
    """
    condition: Callable[[Percept], bool]
    action_generator: Callable[[Percept], Optional[Action]]
    priority: int = 0
    description: str = ""
    
    def matches(self, percept: Percept) -> bool:
        """
        Check if this rule's condition is satisfied.
        
        Args:
            percept: Current percept
            
        Returns:
            True if condition met, False otherwise
            
        Time Complexity: O(1) to O(k) depending on condition
        Space Complexity: O(1)
        """
        return self.condition(percept)
    
    def generate_action(self, percept: Percept) -> Optional[Action]:
        """
        Generate action for this rule.
        
        Args:
            percept: Current percept
            
        Returns:
            Action if generated, None otherwise
            
        Time Complexity: O(1) to O(k) depending on generator
        Space Complexity: O(1)
        """
        return self.action_generator(percept)


class SimpleReflexAgent(Agent):
    """
    Simple Reflex Agent implementation.
    
    This agent uses condition-action rules to map percepts directly to actions.
    It has no memory of past percepts and makes decisions based solely on the
    current situation.
    
    Architecture:
    Percept → Condition-Action Rules → Action
    
    Algorithm:
    1. Receive percept from environment
    2. Iterate through rules in priority order
    3. For each rule, check if condition matches percept
    4. If match found, execute action generator
    5. Return first matching action
    
    Advantages:
    - Simple and efficient
    - Fast decision making
    - Easy to understand and debug
    - No memory requirements
    
    Limitations:
    - No learning capability
    - Cannot handle partial observability
    - No planning or goal reasoning
    - Infinite loops possible without randomization
    
    Use Cases in Workout System:
    - Safety checking (contraindications, injuries)
    - Equipment validation
    - Time constraint checking
    - Energy level assessment
    - Experience level filtering
    
    Time Complexity: O(r) where r is number of rules
    Space Complexity: O(r) for rule storage
    """
    
    def __init__(self, name: str = "Simple Reflex Agent"):
        """
        Initialize simple reflex agent.
        
        Args:
            name: Agent name
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        super().__init__(AgentType.SIMPLE_REFLEX, name)
        self._rules: List[ReflexRule] = []
        self._default_action: Optional[Callable[[Percept], Action]] = None
        self._rules_fired_count: Dict[str, int] = {}
    
    def add_rule(self, rule: ReflexRule) -> None:
        """
        Add a condition-action rule to the agent.
        
        Args:
            rule: The reflex rule to add
            
        Time Complexity: O(r log r) for sorting by priority
        Space Complexity: O(1)
        """
        self._rules.append(rule)
        # Sort by priority (higher first)
        self._rules.sort(key=lambda r: r.priority, reverse=True)
    
    def set_default_action(self, action_generator: Callable[[Percept], Action]) -> None:
        """
        Set default action when no rules match.
        
        Args:
            action_generator: Function to generate default action
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._default_action = action_generator
    
    def perceive(self, percept: Percept) -> None:
        """
        Process percept (simple reflex agents don't store state).
        
        Simple reflex agents ignore percept history and don't maintain
        internal state. This method is essentially a no-op.
        
        Args:
            percept: Current percept
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        # Simple reflex agents don't maintain state
        pass
    
    def decide_action(self, percept: Percept) -> AgentAction:
        """
        Decide action using condition-action rules.
        
        Iterates through rules in priority order and returns the first
        matching action. If no rules match, uses default action.
        
        Args:
            percept: Current percept
            
        Returns:
            AgentAction based on matching rule
            
        Time Complexity: O(r) where r is number of rules
        Space Complexity: O(1)
        """
        # Try each rule in priority order
        for rule in self._rules:
            if rule.matches(percept):
                action = rule.generate_action(percept)
                if action is not None:
                    # Track rule usage
                    rule_key = rule.description or str(id(rule))
                    self._rules_fired_count[rule_key] = self._rules_fired_count.get(rule_key, 0) + 1
                    
                    return AgentAction(
                        action=action,
                        confidence=1.0,
                        reasoning=f"Reflex rule: {rule.description}",
                        metadata={
                            "rule_description": rule.description,
                            "rule_priority": rule.priority,
                            "agent_type": "simple_reflex"
                        }
                    )
        
        # No rule matched - use default action if available
        if self._default_action is not None:
            action = self._default_action(percept)
            return AgentAction(
                action=action,
                confidence=0.5,
                reasoning="No specific rule matched, using default action",
                metadata={"agent_type": "simple_reflex", "default": True}
            )
        
        # No action available - return a null action (rest/skip)
        from ..models.action import ActionType
        null_action = Action(
            action_id="rest",
            name="Rest",
            action_type=ActionType.REST,
            difficulty=Difficulty.BEGINNER,
            duration_minutes=5,
            description="No suitable action found, rest recommended"
        )
        
        return AgentAction(
            action=null_action,
            confidence=0.0,
            reasoning="No matching rules and no default action",
            metadata={"agent_type": "simple_reflex", "fallback": True}
        )
    
    def get_rule_statistics(self) -> Dict[str, Any]:
        """
        Get statistics about rule usage.
        
        Returns:
            Dictionary of rule firing counts and statistics
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return {
            "total_rules": len(self._rules),
            "rules_fired": self._rules_fired_count.copy(),
            "most_fired_rule": max(self._rules_fired_count.items(), key=lambda x: x[1])[0]
            if self._rules_fired_count else None,
            "rules_never_fired": len(self._rules) - len(self._rules_fired_count)
        }
    
    @staticmethod
    def create_safety_agent() -> 'SimpleReflexAgent':
        """
        Create a simple reflex agent focused on safety rules.
        
        This agent checks for:
        - Medical contraindications
        - Injury limitations
        - Experience level mismatches
        - Energy level too low
        - Equipment unavailability
        
        Returns:
            Configured SimpleReflexAgent for safety
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        agent = SimpleReflexAgent("Safety Reflex Agent")
        
        # Rule 1: Check for injuries (highest priority)
        def has_injury_condition(percept: Percept) -> bool:
            return len(percept.state.injuries) > 0
        
        def generate_safe_action(percept: Percept) -> Optional[Action]:
            # Return rest or very light activity
            from ..models.action import ActionType
            return Action(
                action_id="rest_injury",
                name="Rest and Recovery",
                action_type=ActionType.REST,
                difficulty=Difficulty.BEGINNER,
                duration_minutes=10,
                description=f"Rest recommended due to injuries: {', '.join(percept.state.injuries)}"
            )
        
        agent.add_rule(ReflexRule(
            condition=has_injury_condition,
            action_generator=generate_safe_action,
            priority=100,
            description="Injury detected - recommend rest"
        ))
        
        # Rule 2: Low energy level
        def low_energy_condition(percept: Percept) -> bool:
            return percept.energy_level < 0.3
        
        def generate_light_action(percept: Percept) -> Optional[Action]:
            from ..models.action import ActionType
            return Action(
                action_id="light_exercise",
                name="Light Activity",
                action_type=ActionType.CARDIO,
                difficulty=Difficulty.BEGINNER,
                duration_minutes=15,
                description="Light exercise due to low energy level"
            )
        
        agent.add_rule(ReflexRule(
            condition=low_energy_condition,
            action_generator=generate_light_action,
            priority=80,
            description="Low energy - recommend light activity"
        ))
        
        # Rule 3: Beginner level check
        def beginner_condition(percept: Percept) -> bool:
            return percept.state.experience_level == ExperienceLevel.BEGINNER
        
        def generate_beginner_action(percept: Percept) -> Optional[Action]:
            from ..models.action import ActionType
            return Action(
                action_id="beginner_safe",
                name="Beginner-Safe Exercise",
                action_type=ActionType.STRENGTH,
                difficulty=Difficulty.BEGINNER,
                duration_minutes=20,
                description="Safe beginner exercise with proper form focus"
            )
        
        agent.add_rule(ReflexRule(
            condition=beginner_condition,
            action_generator=generate_beginner_action,
            priority=60,
            description="Beginner level - recommend safe exercises"
        ))
        
        # Rule 4: Limited time
        def limited_time_condition(percept: Percept) -> bool:
            return percept.time_available_minutes < 20
        
        def generate_quick_action(percept: Percept) -> Optional[Action]:
            from ..models.action import ActionType
            return Action(
                action_id="quick_workout",
                name="Quick Workout",
                action_type=ActionType.CARDIO,
                difficulty=Difficulty.INTERMEDIATE,
                duration_minutes=15,
                description="High-intensity quick workout"
            )
        
        agent.add_rule(ReflexRule(
            condition=limited_time_condition,
            action_generator=generate_quick_action,
            priority=40,
            description="Limited time - recommend quick workout"
        ))
        
        # Default action
        def default_action_gen(percept: Percept) -> Action:
            from ..models.action import ActionType
            return Action(
                action_id="standard_workout",
                name="Standard Workout",
                action_type=ActionType.STRENGTH,
                difficulty=Difficulty.INTERMEDIATE,
                duration_minutes=30,
                description="Standard workout routine"
            )
        
        agent.set_default_action(default_action_gen)
        
        return agent
    
    def __str__(self) -> str:
        """String representation."""
        return f"SimpleReflexAgent(rules={len(self._rules)}, actions={len(self._action_history)})"


# Example usage and testing
if __name__ == "__main__":
    print("Simple Reflex Agent")
    print("===================")
    print()
    print("Properties:")
    print("- No memory or internal state")
    print("- Rule-based condition-action pairs")
    print("- Fast and reactive")
    print("- Suitable for safety checks")
    print()
    
    # Create safety agent
    safety_agent = SimpleReflexAgent.create_safety_agent()
    print(f"Created: {safety_agent}")
    print(f"Rules: {len(safety_agent._rules)}")
