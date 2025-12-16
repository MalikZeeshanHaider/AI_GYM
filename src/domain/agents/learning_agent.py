"""
Learning Agent Implementation.

A learning agent improves its performance over time by learning from experience.
It has learning capabilities that allow it to adapt and optimize behavior.

Function: performance = LEARN(experience) → improved_behavior

Properties:
- Learns from past experiences
- Improves performance over time
- Adapts to user patterns
- Discovers effective strategies
- Can generalize from examples

Use Case: Personalized recommendations, adaptive difficulty, pattern recognition.

Time Complexity: O(learn) + O(decide)
Space Complexity: O(experience_history) + O(learned_model)
"""

from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, field
from datetime import datetime
from collections import defaultdict
import math

from .agent import Agent, AgentType, Percept, AgentAction
from ..models.state import State, FitnessGoal, ExperienceLevel
from ..models.action import Action, ActionType, Difficulty


@dataclass
class Experience:
    """
    A single experience tuple (s, a, r, s').
    
    Represents:
    - s: state before action
    - a: action taken
    - r: reward received
    - s': resulting state
    
    Attributes:
        state: State before action
        action: Action taken
        reward: Reward received
        next_state: Resulting state
        timestamp: When experience occurred
    """
    state: State
    action: Action
    reward: float
    next_state: State
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class LearningStatistics:
    """
    Statistics about the learning process.
    
    Attributes:
        total_experiences: Number of experiences collected
        average_reward: Average reward over all experiences
        learning_rate: Current learning rate
        exploration_rate: Current exploration rate
        performance_trend: Recent performance trend
        best_actions: Most successful actions learned
    """
    total_experiences: int = 0
    average_reward: float = 0.0
    learning_rate: float = 0.1
    exploration_rate: float = 0.2
    performance_trend: str = "stable"
    best_actions: List[str] = field(default_factory=list)


class LearningAgent(Agent):
    """
    Learning Agent implementation.
    
    This agent learns from experience using Q-learning (a form of reinforcement
    learning). It maintains a Q-table that estimates the value of taking each
    action in each state.
    
    Architecture:
    Percept → Performance Element (decide action)
                     ↓
              Learning Element (improve policy)
                     ↓
              Knowledge Base (Q-values, experiences)
                     ↑
              Critic (evaluate outcomes)
    
    Algorithm (Q-Learning):
    1. Observe current state s
    2. Select action a using ε-greedy policy:
       - With probability ε: explore (random action)
       - With probability 1-ε: exploit (best known action)
    3. Execute action, observe reward r and next state s'
    4. Update Q-value:
       Q(s,a) ← Q(s,a) + α[r + γ·max_a' Q(s',a') - Q(s,a)]
    5. Repeat
    
    Q-Learning Properties:
    - Off-policy: learns optimal policy while following exploratory policy
    - Converges to optimal Q-values under certain conditions
    - Model-free: doesn't require environment model
    - Value-based: learns action values
    
    Advantages:
    - Adapts to user-specific patterns
    - Discovers effective strategies through trial
    - Improves over time
    - Handles changing environments
    - Personalizes to individual users
    
    Limitations:
    - Requires exploration period
    - May make suboptimal decisions early
    - Needs reward signal design
    - Convergence can be slow
    - State/action space can be large
    
    Use Cases in Workout System:
    - Learn user exercise preferences
    - Discover effective exercise combinations
    - Adapt difficulty progression rate
    - Personalize workout timing
    - Optimize recovery periods
    
    Time Complexity: O(1) for Q-lookup, O(E) for learning updates
    Space Complexity: O(|S| × |A|) for Q-table
    """
    
    def __init__(
        self,
        initial_state: State,
        available_actions: List[Action],
        learning_rate: float = 0.1,
        discount_factor: float = 0.9,
        exploration_rate: float = 0.2,
        name: str = "Learning Agent"
    ):
        """
        Initialize learning agent.
        
        Args:
            initial_state: Initial state
            available_actions: Actions agent can use
            learning_rate: Learning rate α (0-1)
            discount_factor: Discount factor γ (0-1)
            exploration_rate: Exploration rate ε (0-1)
            name: Agent name
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        super().__init__(AgentType.LEARNING, name)
        self._current_state = initial_state
        self._available_actions = available_actions
        
        # Learning parameters
        self._learning_rate = learning_rate  # α: how much to update Q-values
        self._discount_factor = discount_factor  # γ: importance of future rewards
        self._exploration_rate = exploration_rate  # ε: probability of random action
        
        # Q-table: Q(state, action) → expected value
        # Using state signature and action ID as keys
        self._q_table: Dict[Tuple[str, str], float] = defaultdict(float)
        
        # Experience replay buffer
        self._experience_buffer: List[Experience] = []
        self._max_buffer_size = 1000
        
        # Statistics and tracking
        self._statistics = LearningStatistics(
            learning_rate=learning_rate,
            exploration_rate=exploration_rate
        )
        self._episode_rewards: List[float] = []
        self._last_state: Optional[State] = None
        self._last_action: Optional[Action] = None
    
    @property
    def q_table(self) -> Dict[Tuple[str, str], float]:
        """Get the Q-table."""
        return dict(self._q_table)
    
    @property
    def statistics(self) -> LearningStatistics:
        """Get learning statistics."""
        return self._statistics
    
    def perceive(self, percept: Percept) -> None:
        """
        Process percept and learn from previous experience.
        
        If we have a previous (state, action) pair, this creates an experience
        tuple and updates the Q-table.
        
        Args:
            percept: Current percept
            
        Time Complexity: O(1) for Q-update
        Space Complexity: O(1) per experience
        """
        current_state = percept.state
        
        # If we have previous state and action, create experience
        if self._last_state is not None and self._last_action is not None:
            # Calculate reward from feedback
            reward = self._calculate_reward(percept)
            
            # Create experience
            experience = Experience(
                state=self._last_state,
                action=self._last_action,
                reward=reward,
                next_state=current_state
            )
            
            # Store experience
            self._add_experience(experience)
            
            # Update Q-value (Q-learning update rule)
            self._update_q_value(experience)
            
            # Update statistics
            self._statistics.total_experiences += 1
            self._episode_rewards.append(reward)
            
            # Update average reward
            if self._statistics.total_experiences > 0:
                self._statistics.average_reward = sum(self._episode_rewards) / len(self._episode_rewards)
        
        # Update current state
        self._current_state = current_state
    
    def decide_action(self, percept: Percept) -> AgentAction:
        """
        Select action using ε-greedy policy.
        
        With probability ε: explore (random action)
        With probability 1-ε: exploit (best action from Q-table)
        
        Args:
            percept: Current percept
            
        Returns:
            Selected action
            
        Time Complexity: O(A) for max Q-value
        Space Complexity: O(1)
        """
        import random
        
        # Get applicable actions
        applicable_actions = [
            action for action in self._available_actions
            if action.is_applicable(self._current_state)
        ]
        
        if not applicable_actions:
            return self._generate_default_action("No applicable actions")
        
        # ε-greedy action selection
        if random.random() < self._exploration_rate:
            # Explore: select random action
            selected_action = random.choice(applicable_actions)
            reasoning = f"Exploring (ε={self._exploration_rate:.2f})"
            is_exploring = True
        else:
            # Exploit: select action with highest Q-value
            selected_action = self._get_best_action(self._current_state, applicable_actions)
            q_value = self._get_q_value(self._current_state, selected_action)
            reasoning = f"Exploiting (Q={q_value:.3f})"
            is_exploring = False
        
        # Store for next learning step
        self._last_state = self._current_state
        self._last_action = selected_action
        
        # Calculate confidence based on Q-value and experience
        confidence = self._calculate_confidence(self._current_state, selected_action)
        
        return AgentAction(
            action=selected_action,
            confidence=confidence,
            reasoning=reasoning,
            metadata={
                "agent_type": "learning",
                "exploring": is_exploring,
                "q_value": self._get_q_value(self._current_state, selected_action),
                "experiences": self._statistics.total_experiences,
                "avg_reward": self._statistics.average_reward
            }
        )
    
    def _calculate_reward(self, percept: Percept) -> float:
        """
        Calculate reward from percept feedback.
        
        Reward components:
        - Positive: progress toward goals, user satisfaction
        - Negative: injuries, excessive fatigue, constraint violations
        
        Args:
            percept: Current percept with feedback
            
        Returns:
            Reward value
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        reward = 0.0
        
        # Base reward: goal progress
        if self._last_state is not None:
            fitness_improvement = percept.state.current_fitness_level - self._last_state.current_fitness_level
            reward += fitness_improvement * 10.0
        
        # Reward from feedback
        if percept.previous_action_feedback:
            feedback = percept.previous_action_feedback
            
            # User satisfaction
            if "satisfaction" in feedback:
                reward += feedback["satisfaction"] * 5.0
            
            # Completion
            if feedback.get("completed", False):
                reward += 5.0
            else:
                reward -= 2.0
            
            # Injury or pain
            if feedback.get("injury", False):
                reward -= 20.0
            
            # Excessive fatigue
            if feedback.get("exhausted", False):
                reward -= 5.0
        
        # Energy level penalty (if very low)
        if percept.energy_level < 0.2:
            reward -= 3.0
        
        return reward
    
    def _update_q_value(self, experience: Experience) -> None:
        """
        Update Q-value using Q-learning update rule.
        
        Q(s,a) ← Q(s,a) + α[r + γ·max_a' Q(s',a') - Q(s,a)]
        
        Args:
            experience: Experience tuple (s, a, r, s')
            
        Time Complexity: O(A) for finding max Q-value
        Space Complexity: O(1)
        """
        state = experience.state
        action = experience.action
        reward = experience.reward
        next_state = experience.next_state
        
        # Current Q-value
        current_q = self._get_q_value(state, action)
        
        # Maximum Q-value for next state
        applicable_next_actions = [
            a for a in self._available_actions
            if a.is_applicable(next_state)
        ]
        
        if applicable_next_actions:
            max_next_q = max(
                self._get_q_value(next_state, a)
                for a in applicable_next_actions
            )
        else:
            max_next_q = 0.0
        
        # Q-learning update
        td_error = reward + self._discount_factor * max_next_q - current_q
        new_q = current_q + self._learning_rate * td_error
        
        # Update Q-table
        self._set_q_value(state, action, new_q)
    
    def _get_q_value(self, state: State, action: Action) -> float:
        """
        Get Q-value for state-action pair.
        
        Args:
            state: State
            action: Action
            
        Returns:
            Q-value
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        key = (self._state_signature(state), action.action_id)
        return self._q_table[key]
    
    def _set_q_value(self, state: State, action: Action, value: float) -> None:
        """
        Set Q-value for state-action pair.
        
        Args:
            state: State
            action: Action
            value: New Q-value
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        key = (self._state_signature(state), action.action_id)
        self._q_table[key] = value
    
    def _state_signature(self, state: State) -> str:
        """
        Create a signature for state (for Q-table indexing).
        
        Uses key state features to create a hashable signature.
        
        Args:
            state: State to signature
            
        Returns:
            String signature
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return f"{state.fitness_goal.value}_{state.experience_level.value}_{state.current_fitness_level}"
    
    def _get_best_action(self, state: State, actions: List[Action]) -> Action:
        """
        Get action with highest Q-value for state.
        
        Args:
            state: Current state
            actions: Available actions
            
        Returns:
            Best action
            
        Time Complexity: O(A)
        Space Complexity: O(1)
        """
        return max(actions, key=lambda a: self._get_q_value(state, a))
    
    def _add_experience(self, experience: Experience) -> None:
        """
        Add experience to replay buffer.
        
        Args:
            experience: Experience to add
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._experience_buffer.append(experience)
        
        # Keep buffer size limited
        if len(self._experience_buffer) > self._max_buffer_size:
            self._experience_buffer.pop(0)
    
    def _calculate_confidence(self, state: State, action: Action) -> float:
        """
        Calculate confidence in action selection.
        
        Higher confidence when:
        - More experiences with this state-action pair
        - Higher Q-value
        - Lower exploration rate
        
        Args:
            state: Current state
            action: Selected action
            
        Returns:
            Confidence score (0.0-1.0)
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        q_value = self._get_q_value(state, action)
        
        # Base confidence from Q-value (normalized)
        q_confidence = 1.0 / (1.0 + math.exp(-q_value))  # Sigmoid
        
        # Boost with experience
        experience_count = len(self._experience_buffer)
        experience_boost = min(0.3, experience_count / 100.0)
        
        # Reduce during exploration
        exploration_penalty = self._exploration_rate * 0.3
        
        confidence = q_confidence + experience_boost - exploration_penalty
        
        return min(1.0, max(0.0, confidence))
    
    def _generate_default_action(self, reason: str) -> AgentAction:
        """Generate default action."""
        default_action = Action(
            action_id="rest_learning",
            name="Rest",
            action_type=ActionType.REST,
            difficulty=Difficulty.BEGINNER,
            duration_minutes=10,
            description="Default action during learning"
        )
        
        return AgentAction(
            action=default_action,
            confidence=0.3,
            reasoning=reason,
            metadata={"agent_type": "learning", "default": True}
        )
    
    def decay_exploration(self, decay_rate: float = 0.99) -> None:
        """
        Decay exploration rate over time.
        
        As agent learns, reduce exploration to exploit learned knowledge.
        
        Args:
            decay_rate: Decay multiplier (< 1.0)
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._exploration_rate *= decay_rate
        self._exploration_rate = max(0.01, self._exploration_rate)  # Minimum 1%
        self._statistics.exploration_rate = self._exploration_rate
    
    def get_learned_policy(self) -> Dict[str, str]:
        """
        Extract learned policy (best action for each state).
        
        Returns:
            Dictionary mapping state signatures to best action IDs
            
        Time Complexity: O(|S| × |A|)
        Space Complexity: O(|S|)
        """
        policy = {}
        
        # Group Q-values by state
        state_actions = defaultdict(list)
        for (state_sig, action_id), q_value in self._q_table.items():
            state_actions[state_sig].append((action_id, q_value))
        
        # For each state, find best action
        for state_sig, actions in state_actions.items():
            best_action = max(actions, key=lambda x: x[1])[0]
            policy[state_sig] = best_action
        
        return policy
    
    def get_learning_summary(self) -> Dict[str, Any]:
        """
        Get summary of learning progress.
        
        Returns:
            Dictionary with learning statistics
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return {
            "total_experiences": self._statistics.total_experiences,
            "average_reward": self._statistics.average_reward,
            "learning_rate": self._learning_rate,
            "exploration_rate": self._exploration_rate,
            "discount_factor": self._discount_factor,
            "q_table_size": len(self._q_table),
            "experience_buffer_size": len(self._experience_buffer),
            "recent_rewards": self._episode_rewards[-10:] if self._episode_rewards else []
        }
    
    def __str__(self) -> str:
        """String representation."""
        return (
            f"LearningAgent(experiences={self._statistics.total_experiences}, "
            f"q_entries={len(self._q_table)}, "
            f"avg_reward={self._statistics.average_reward:.2f})"
        )


# Example usage and testing
if __name__ == "__main__":
    print("Learning Agent (Q-Learning)")
    print("===========================")
    print()
    print("Properties:")
    print("- Learns from experience")
    print("- Uses Q-learning algorithm")
    print("- ε-greedy exploration")
    print("- Adapts over time")
    print("- Discovers optimal policy")
