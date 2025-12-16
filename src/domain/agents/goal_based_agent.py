"""
Goal-Based Agent Implementation.

A goal-based agent makes decisions by considering the desirability of goal
states. It uses search and planning to find action sequences that achieve goals.

Function: action = GOAL-BASED(percept, state, goals, search_algorithm)

Properties:
- Explicit goal representation
- Uses search algorithms to plan
- Can handle multiple goals
- More flexible than reflex agents
- Reasons about future consequences

Use Case: Long-term workout planning, goal achievement, progressive programs.

Time Complexity: O(search) + O(plan_execution)
Space Complexity: O(search_space) + O(plan)
"""

from typing import List, Dict, Any, Optional, Set
from dataclasses import dataclass, field
from datetime import datetime

from .agent import Agent, AgentType, Percept, AgentAction
from ..models.state import State, FitnessGoal, ExperienceLevel
from ..models.action import Action, ActionType
from ..search.search_problem import SearchProblem, SearchSolution
from ..search.astar import AStarSearch
from ..search.bfs import BreadthFirstSearch


@dataclass
class Goal:
    """
    Representation of an agent goal.
    
    Attributes:
        goal_id: Unique identifier
        description: Human-readable description
        target_state: Desired state to achieve
        priority: Goal priority (higher = more important)
        deadline: Optional deadline for goal
        is_achieved: Whether goal has been achieved
        progress: Progress toward goal (0.0-1.0)
        metadata: Additional goal information
    """
    goal_id: str
    description: str
    target_state: State
    priority: int = 1
    deadline: Optional[datetime] = None
    is_achieved: bool = False
    progress: float = 0.0
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def evaluate_progress(self, current_state: State) -> float:
        """
        Evaluate progress toward this goal.
        
        Args:
            current_state: Current state
            
        Returns:
            Progress score (0.0-1.0)
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        # Simple progress: how close are we to target fitness level
        if current_state.current_fitness_level >= self.target_state.current_fitness_level:
            return 1.0
        
        # Calculate progress based on fitness level gap
        gap = self.target_state.current_fitness_level - current_state.current_fitness_level
        max_gap = 10.0  # Assume max fitness level gap
        self.progress = max(0.0, 1.0 - (gap / max_gap))
        
        return self.progress
    
    def is_satisfied(self, current_state: State) -> bool:
        """
        Check if goal is satisfied by current state.
        
        Args:
            current_state: Current state
            
        Returns:
            True if goal achieved, False otherwise
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        # Check if target state conditions are met
        self.is_achieved = current_state.is_goal_state(
            self.target_state.fitness_goal,
            self.target_state.target_weight_kg
        )
        return self.is_achieved


class WorkoutSearchProblem(SearchProblem):
    """
    Search problem for finding workout plans to achieve goals.
    
    This problem defines:
    - Initial state: Current user fitness state
    - Goal state: Desired fitness state
    - Actions: Workout exercises
    - Cost: Time, difficulty, energy expenditure
    """
    
    def __init__(
        self, 
        initial_state: State, 
        goal_state: State,
        available_actions: List[Action]
    ):
        """
        Initialize workout search problem.
        
        Args:
            initial_state: Starting state
            goal_state: Target state
            available_actions: List of possible actions
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        super().__init__(initial_state, goal_state)
        self._available_actions = available_actions
    
    def get_available_actions(self, state: State) -> List[Action]:
        """
        Get actions applicable in the given state.
        
        Args:
            state: Current state
            
        Returns:
            List of applicable actions
            
        Time Complexity: O(A) where A is total actions
        Space Complexity: O(k) where k is applicable actions
        """
        return [
            action for action in self._available_actions
            if action.is_applicable(state)
        ]
    
    def get_successor(self, state: State, action: Action) -> State:
        """
        Apply action to get successor state.
        
        Args:
            state: Current state
            action: Action to apply
            
        Returns:
            Resulting state
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return state.transition(action)
    
    def is_goal(self, state: State) -> bool:
        """
        Check if state satisfies goal.
        
        Args:
            state: State to test
            
        Returns:
            True if goal state, False otherwise
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return state.is_goal_state(
            self._goal_state.fitness_goal,
            self._goal_state.target_weight_kg
        )
    
    def get_action_cost(self, state: State, action: Action, next_state: State) -> float:
        """
        Calculate cost of applying action.
        
        Args:
            state: Current state
            action: Action being applied
            next_state: Resulting state
            
        Returns:
            Action cost
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return action.calculate_cost()
    
    def get_heuristic(self, state: State) -> float:
        """
        Estimate cost from state to goal.
        
        Heuristic: fitness level gap + weight difference
        
        Args:
            state: State to evaluate
            
        Returns:
            Estimated cost to goal
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        fitness_gap = max(0, self._goal_state.current_fitness_level - state.current_fitness_level)
        weight_gap = abs(self._goal_state.target_weight_kg - state.weight_kg)
        
        # Heuristic: fitness gap * 10 + weight gap
        return fitness_gap * 10.0 + weight_gap


class GoalBasedAgent(Agent):
    """
    Goal-Based Agent implementation.
    
    This agent formulates goals and uses search algorithms to find action
    sequences (plans) that achieve those goals. It's more flexible than
    reflex agents because it reasons about future consequences.
    
    Architecture:
    Percept → Update State → Goal Formulation → Search/Planning → Action
                                                        ↓
                                              (stores and executes plan)
    
    Algorithm:
    1. Receive percept and update state
    2. Evaluate current goals
    3. If no active plan or plan failed:
       a. Formulate/update goals
       b. Create search problem
       c. Run search algorithm to find plan
       d. Store plan for execution
    4. Execute next action from plan
    5. Return action
    
    Advantages:
    - Explicit goal representation
    - Plans for future (not just reactive)
    - Can achieve complex objectives
    - Flexible and adaptable
    
    Limitations:
    - Search can be computationally expensive
    - Assumes environment is predictable
    - May need replanning if environment changes
    - No utility comparison between goals
    
    Use Cases in Workout System:
    - Multi-week training programs
    - Progressive overload planning
    - Competition preparation
    - Skill acquisition sequences
    - Recovery and periodization
    
    Time Complexity: O(search) for planning, O(1) for execution
    Space Complexity: O(plan_length) for storing plan
    """
    
    def __init__(
        self, 
        initial_state: State,
        available_actions: List[Action],
        name: str = "Goal-Based Agent"
    ):
        """
        Initialize goal-based agent.
        
        Args:
            initial_state: Initial state
            available_actions: Actions agent can use
            name: Agent name
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        super().__init__(AgentType.GOAL_BASED, name)
        self._current_state = initial_state
        self._available_actions = available_actions
        self._goals: List[Goal] = []
        self._active_plan: List[Action] = []
        self._plan_index = 0
        self._replanning_threshold = 0.3  # Replan if progress < 30%
        self._search_algorithm = AStarSearch(use_graph_search=True)
    
    @property
    def goals(self) -> List[Goal]:
        """Get current goals."""
        return self._goals
    
    @property
    def active_plan(self) -> List[Action]:
        """Get current plan being executed."""
        return self._active_plan
    
    def add_goal(self, goal: Goal) -> None:
        """
        Add a new goal to the agent.
        
        Args:
            goal: Goal to add
            
        Time Complexity: O(n log n) for sorting by priority
        Space Complexity: O(1)
        """
        self._goals.append(goal)
        # Sort goals by priority (highest first)
        self._goals.sort(key=lambda g: g.priority, reverse=True)
    
    def perceive(self, percept: Percept) -> None:
        """
        Update state and evaluate goals.
        
        Args:
            percept: Current percept
            
        Time Complexity: O(g) where g is number of goals
        Space Complexity: O(1)
        """
        # Update current state
        self._current_state = percept.state
        
        # Evaluate progress on all goals
        for goal in self._goals:
            goal.evaluate_progress(self._current_state)
            goal.is_satisfied(self._current_state)
    
    def decide_action(self, percept: Percept) -> AgentAction:
        """
        Decide action using goal-based planning.
        
        Decision process:
        1. Check if we need to replan
        2. If yes, formulate search problem and find plan
        3. Execute next action from plan
        
        Args:
            percept: Current percept
            
        Returns:
            Next action from plan
            
        Time Complexity: O(search) if replanning, O(1) otherwise
        Space Complexity: O(plan)
        """
        # Check if we need to create or update plan
        needs_replanning = self._needs_replanning()
        
        if needs_replanning:
            # Find highest priority unachieved goal
            target_goal = self._select_goal()
            
            if target_goal is None:
                # No goals or all achieved - return default action
                return self._generate_default_action("All goals achieved")
            
            # Create search problem for this goal
            problem = WorkoutSearchProblem(
                initial_state=self._current_state,
                goal_state=target_goal.target_state,
                available_actions=self._available_actions
            )
            
            # Search for plan
            solution = self._search_algorithm.search(
                problem,
                max_iterations=1000  # Limit search
            )
            
            if solution.success:
                self._active_plan = solution.path
                self._plan_index = 0
                reasoning = (
                    f"Created plan to achieve goal: {target_goal.description}. "
                    f"Plan length: {len(self._active_plan)} actions, "
                    f"estimated cost: {solution.path_cost:.2f}"
                )
            else:
                # Search failed - use heuristic action
                return self._generate_fallback_action(
                    target_goal,
                    "Search failed to find plan"
                )
        else:
            reasoning = f"Executing action {self._plan_index + 1}/{len(self._active_plan)} from active plan"
        
        # Execute next action from plan
        if self._plan_index < len(self._active_plan):
            action = self._active_plan[self._plan_index]
            self._plan_index += 1
            
            return AgentAction(
                action=action,
                confidence=0.9,
                reasoning=reasoning,
                metadata={
                    "agent_type": "goal_based",
                    "plan_progress": f"{self._plan_index}/{len(self._active_plan)}",
                    "active_goal": self._goals[0].description if self._goals else None,
                    "replanned": needs_replanning
                }
            )
        else:
            # Plan exhausted
            self._active_plan = []
            self._plan_index = 0
            return self._generate_default_action("Plan completed")
    
    def _needs_replanning(self) -> bool:
        """
        Determine if agent needs to create a new plan.
        
        Replanning needed if:
        - No active plan
        - Plan exhausted
        - Goals changed significantly
        - Progress below threshold
        
        Returns:
            True if replanning needed, False otherwise
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if not self._active_plan or self._plan_index >= len(self._active_plan):
            return True
        
        # Check if goals have changed or progress is poor
        if self._goals:
            highest_priority_goal = self._goals[0]
            if highest_priority_goal.is_achieved:
                return True  # Goal achieved, need new goal
            if highest_priority_goal.progress < self._replanning_threshold:
                return False  # Continue with current plan
        
        return False
    
    def _select_goal(self) -> Optional[Goal]:
        """
        Select highest priority unachieved goal.
        
        Returns:
            Selected goal or None if no goals
            
        Time Complexity: O(g) where g is number of goals
        Space Complexity: O(1)
        """
        for goal in self._goals:
            if not goal.is_achieved:
                return goal
        return None
    
    def _generate_default_action(self, reason: str) -> AgentAction:
        """Generate a default action when no plan available."""
        default_action = Action(
            action_id="maintenance",
            name="Maintenance Workout",
            action_type=ActionType.STRENGTH,
            difficulty=self._current_state.experience_level,
            duration_minutes=30,
            description="General fitness maintenance"
        )
        
        return AgentAction(
            action=default_action,
            confidence=0.5,
            reasoning=reason,
            metadata={"agent_type": "goal_based", "default": True}
        )
    
    def _generate_fallback_action(self, goal: Goal, reason: str) -> AgentAction:
        """Generate fallback action when planning fails."""
        # Use heuristic: select action that moves toward goal
        action_type = self._goal_to_action_type(goal.target_state.fitness_goal)
        
        fallback_action = Action(
            action_id=f"fallback_{action_type.value.lower()}",
            name=f"{action_type.value} Training",
            action_type=action_type,
            difficulty=self._current_state.experience_level,
            duration_minutes=30,
            description=f"Heuristic action for goal: {goal.description}"
        )
        
        return AgentAction(
            action=fallback_action,
            confidence=0.6,
            reasoning=f"{reason}. Using heuristic action.",
            metadata={"agent_type": "goal_based", "fallback": True}
        )
    
    def _goal_to_action_type(self, fitness_goal: FitnessGoal) -> ActionType:
        """Map fitness goal to action type."""
        mapping = {
            FitnessGoal.WEIGHT_LOSS: ActionType.CARDIO,
            FitnessGoal.MUSCLE_GAIN: ActionType.STRENGTH,
            FitnessGoal.ENDURANCE: ActionType.CARDIO,
            FitnessGoal.FLEXIBILITY: ActionType.FLEXIBILITY,
            FitnessGoal.GENERAL_FITNESS: ActionType.STRENGTH,
            FitnessGoal.ATHLETIC_PERFORMANCE: ActionType.STRENGTH
        }
        return mapping.get(fitness_goal, ActionType.STRENGTH)
    
    def get_goal_summary(self) -> Dict[str, Any]:
        """
        Get summary of goals and progress.
        
        Returns:
            Dictionary with goal information
            
        Time Complexity: O(g)
        Space Complexity: O(g)
        """
        return {
            "total_goals": len(self._goals),
            "achieved_goals": sum(1 for g in self._goals if g.is_achieved),
            "active_plan_length": len(self._active_plan),
            "plan_progress": f"{self._plan_index}/{len(self._active_plan)}" if self._active_plan else "No plan",
            "goals": [
                {
                    "description": g.description,
                    "priority": g.priority,
                    "achieved": g.is_achieved,
                    "progress": f"{g.progress * 100:.1f}%"
                }
                for g in self._goals
            ]
        }
    
    def __str__(self) -> str:
        """String representation."""
        return (
            f"GoalBasedAgent(goals={len(self._goals)}, "
            f"plan={len(self._active_plan)}, "
            f"progress={self._plan_index}/{len(self._active_plan)})"
        )


# Example usage and testing
if __name__ == "__main__":
    print("Goal-Based Agent")
    print("================")
    print()
    print("Properties:")
    print("- Explicit goal representation")
    print("- Uses search for planning")
    print("- Executes multi-step plans")
    print("- Reasons about future")
