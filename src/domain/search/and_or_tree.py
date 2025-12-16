"""
AND/OR Tree Implementation for Exercise Alternatives.

AND/OR trees represent problems where:
- OR nodes: Choose one alternative among children (e.g., choose an exercise)
- AND nodes: All children must be satisfied (e.g., complete all workout phases)

This is useful for representing exercise alternatives and dependencies in
workout planning where different exercises can achieve the same goal.

Time Complexity: Varies by search algorithm
Space Complexity: O(n) where n is number of nodes in tree
"""

from dataclasses import dataclass, field
from typing import List, Optional, Set, Callable, Any
from enum import Enum

from ..models.action import Action
from ..models.state import State
from ..models.exercise import Exercise


class NodeType(Enum):
    """Type of node in AND/OR tree."""
    AND = "AND"  # All children must be satisfied
    OR = "OR"    # At least one child must be satisfied
    LEAF = "LEAF"  # Terminal node (no children)


@dataclass
class ANDORNode:
    """
    Node in an AND/OR tree.
    
    Attributes:
        node_id: Unique identifier for the node
        node_type: AND, OR, or LEAF
        value: Associated value (action, exercise, or constraint)
        children: List of child nodes
        parent: Parent node (None for root)
        cost: Cost associated with this node
        solved: Whether this node has been solved
        metadata: Additional node information
    """
    node_id: str
    node_type: NodeType
    value: Any = None
    children: List['ANDORNode'] = field(default_factory=list)
    parent: Optional['ANDORNode'] = None
    cost: float = 0.0
    solved: bool = False
    metadata: dict = field(default_factory=dict)
    
    def is_leaf(self) -> bool:
        """
        Check if node is a leaf node.
        
        Returns:
            True if leaf, False otherwise
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.node_type == NodeType.LEAF or len(self.children) == 0
    
    def is_and(self) -> bool:
        """
        Check if node is an AND node.
        
        Returns:
            True if AND node, False otherwise
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.node_type == NodeType.AND
    
    def is_or(self) -> bool:
        """
        Check if node is an OR node.
        
        Returns:
            True if OR node, False otherwise
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.node_type == NodeType.OR
    
    def add_child(self, child: 'ANDORNode') -> None:
        """
        Add a child node.
        
        Args:
            child: The child node to add
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.children.append(child)
        child.parent = self
    
    def get_solution_cost(self) -> float:
        """
        Calculate the cost of the solution rooted at this node.
        
        For AND nodes: sum of all children's costs
        For OR nodes: minimum child cost
        For LEAF nodes: node's own cost
        
        Returns:
            Total solution cost
            
        Time Complexity: O(n) where n is nodes in subtree
        Space Complexity: O(h) where h is height (recursion depth)
        """
        if self.is_leaf():
            return self.cost
        
        if self.is_and():
            # AND node: sum all children
            return self.cost + sum(child.get_solution_cost() for child in self.children)
        else:
            # OR node: take minimum child
            if not self.children:
                return self.cost
            return self.cost + min(child.get_solution_cost() for child in self.children)
    
    def __str__(self) -> str:
        """String representation."""
        return f"ANDORNode(id={self.node_id}, type={self.node_type.value}, solved={self.solved})"
    
    def __repr__(self) -> str:
        """Detailed representation."""
        return self.__str__()


class ANDORTree:
    """
    AND/OR Tree for representing problems with alternatives and dependencies.
    
    The tree supports:
    - OR nodes: Alternative solutions (choose one)
    - AND nodes: Required components (need all)
    - LEAF nodes: Terminal actions/states
    
    Solving an AND/OR tree means finding a solution subtree where:
    - All AND nodes have all children solved
    - All OR nodes have at least one child solved
    - All LEAFs are achievable
    
    Time Complexity: O(b^d) worst case (b=branching, d=depth)
    Space Complexity: O(n) where n is number of nodes
    """
    
    def __init__(self, root: ANDORNode):
        """
        Initialize AND/OR tree.
        
        Args:
            root: The root node of the tree
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._root = root
        self._nodes: dict[str, ANDORNode] = {}
        self._register_node(root)
    
    @property
    def root(self) -> ANDORNode:
        """Get the root node."""
        return self._root
    
    def _register_node(self, node: ANDORNode) -> None:
        """
        Register a node in the tree (for fast lookup).
        
        Args:
            node: The node to register
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._nodes[node.node_id] = node
        for child in node.children:
            self._register_node(child)
    
    def get_node(self, node_id: str) -> Optional[ANDORNode]:
        """
        Get a node by ID.
        
        Args:
            node_id: The node identifier
            
        Returns:
            The node if found, None otherwise
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self._nodes.get(node_id)
    
    def solve_tree(self) -> bool:
        """
        Solve the AND/OR tree using bottom-up propagation.
        
        Algorithm:
        1. Start from leaf nodes
        2. Mark LEAFs as solved if achievable
        3. For OR nodes: solved if any child solved
        4. For AND nodes: solved if all children solved
        5. Propagate upward to root
        
        Returns:
            True if tree is solvable, False otherwise
            
        Time Complexity: O(n) where n is number of nodes
        Space Complexity: O(h) where h is height (recursion)
        """
        return self._solve_node(self._root)
    
    def _solve_node(self, node: ANDORNode) -> bool:
        """
        Recursively solve a node.
        
        Args:
            node: The node to solve
            
        Returns:
            True if node is solvable, False otherwise
            
        Time Complexity: O(n) for subtree
        Space Complexity: O(h) for recursion
        """
        # Base case: leaf nodes are solved if marked as achievable
        if node.is_leaf():
            # Can be marked solved by external logic
            return node.solved
        
        # Recursively solve children
        child_results = [self._solve_node(child) for child in node.children]
        
        # Determine if this node is solved based on type
        if node.is_and():
            # AND node: all children must be solved
            node.solved = all(child_results)
        else:
            # OR node: at least one child must be solved
            node.solved = any(child_results)
        
        return node.solved
    
    def get_solution(self) -> Optional[List[ANDORNode]]:
        """
        Extract a solution path from the solved tree.
        
        For OR nodes, selects the best (lowest cost) solved child.
        For AND nodes, includes all solved children.
        
        Returns:
            List of nodes in the solution, or None if unsolvable
            
        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if not self._root.solved:
            return None
        
        return self._extract_solution(self._root)
    
    def _extract_solution(self, node: ANDORNode) -> List[ANDORNode]:
        """
        Recursively extract solution from a solved node.
        
        Args:
            node: The node to extract solution from
            
        Returns:
            List of nodes in solution
            
        Time Complexity: O(n) for subtree
        Space Complexity: O(n)
        """
        solution = [node]
        
        if node.is_leaf():
            return solution
        
        if node.is_and():
            # AND node: include all children
            for child in node.children:
                if child.solved:
                    solution.extend(self._extract_solution(child))
        else:
            # OR node: select best solved child
            solved_children = [c for c in node.children if c.solved]
            if solved_children:
                best_child = min(solved_children, key=lambda c: c.get_solution_cost())
                solution.extend(self._extract_solution(best_child))
        
        return solution
    
    def get_all_solutions(self, max_solutions: int = 10) -> List[List[ANDORNode]]:
        """
        Find all possible solutions (up to max_solutions).
        
        Args:
            max_solutions: Maximum number of solutions to return
            
        Returns:
            List of all solution paths
            
        Time Complexity: O(n * s) where s is number of solutions
        Space Complexity: O(n * s)
        """
        if not self._root.solved:
            return []
        
        all_solutions = []
        self._find_all_solutions(self._root, [], all_solutions, max_solutions)
        return all_solutions
    
    def _find_all_solutions(
        self, 
        node: ANDORNode, 
        current_path: List[ANDORNode],
        all_solutions: List[List[ANDORNode]],
        max_solutions: int
    ) -> None:
        """
        Recursively find all solutions.
        
        Args:
            node: Current node
            current_path: Current solution path
            all_solutions: Accumulated solutions
            max_solutions: Stop when this many solutions found
            
        Time Complexity: O(n * s)
        Space Complexity: O(n * s)
        """
        if len(all_solutions) >= max_solutions:
            return
        
        current_path = current_path + [node]
        
        if node.is_leaf():
            all_solutions.append(current_path[:])
            return
        
        if node.is_and():
            # AND node: must include all children
            # Generate one solution with all children
            for child in node.children:
                if child.solved:
                    self._find_all_solutions(child, current_path, all_solutions, max_solutions)
        else:
            # OR node: each solved child is a separate solution
            for child in node.children:
                if child.solved:
                    self._find_all_solutions(child, current_path, all_solutions, max_solutions)
    
    def visualize(self, node: Optional[ANDORNode] = None, indent: int = 0) -> str:
        """
        Create a text visualization of the tree.
        
        Args:
            node: Node to visualize (None = root)
            indent: Indentation level
            
        Returns:
            String representation of tree structure
            
        Time Complexity: O(n)
        Space Complexity: O(h) for recursion
        """
        if node is None:
            node = self._root
        
        prefix = "  " * indent
        status = "✓" if node.solved else "✗"
        lines = [f"{prefix}{status} [{node.node_type.value}] {node.node_id} (cost={node.cost:.2f})"]
        
        for child in node.children:
            lines.append(self.visualize(child, indent + 1))
        
        return "\n".join(lines)
    
    def __str__(self) -> str:
        """String representation."""
        return f"ANDORTree(root={self._root.node_id}, nodes={len(self._nodes)}, solved={self._root.solved})"


class ExerciseAlternativeTree(ANDORTree):
    """
    Specialized AND/OR tree for exercise alternatives in workout planning.
    
    Structure:
    - Root: Overall workout (AND node)
    - Level 1: Workout phases (AND nodes) - warmup, main, cooldown
    - Level 2: Exercise categories (OR nodes) - alternative exercises
    - Leaves: Individual exercises (LEAF nodes)
    
    Time Complexity: Same as ANDORTree
    Space Complexity: Same as ANDORTree
    """
    
    @staticmethod
    def create_from_exercises(
        exercises: List[Exercise],
        state: State,
        group_by: str = "category"
    ) -> 'ExerciseAlternativeTree':
        """
        Create an exercise alternative tree from a list of exercises.
        
        Args:
            exercises: List of available exercises
            state: Current user state (for filtering)
            group_by: How to group exercises ("category", "muscle", "equipment")
            
        Returns:
            ExerciseAlternativeTree with exercise alternatives
            
        Time Complexity: O(n) where n is number of exercises
        Space Complexity: O(n)
        """
        # Create root (complete workout)
        root = ANDORNode(
            node_id="workout",
            node_type=NodeType.AND,
            value="Complete Workout",
            cost=0.0
        )
        
        # Group exercises
        groups = {}
        for exercise in exercises:
            exp_level = state.experience_level.value if hasattr(state.experience_level, 'value') else str(state.experience_level)
            if not exercise.is_suitable_for_level(exp_level):
                continue
            
            # Determine group key
            if group_by == "category":
                key = exercise.exercise_type.value
            elif group_by == "muscle":
                key = exercise.primary_muscles[0] if exercise.primary_muscles else "General"
            else:  # equipment
                key = exercise.equipment
            
            if key not in groups:
                groups[key] = []
            groups[key].append(exercise)
        
        # Create OR nodes for each group (alternatives)
        for group_name, group_exercises in groups.items():
            group_node = ANDORNode(
                node_id=f"group_{group_name}",
                node_type=NodeType.OR,
                value=group_name,
                cost=0.0
            )
            root.add_child(group_node)
            
            # Create LEAF nodes for each exercise
            for exercise in group_exercises:
                exercise_node = ANDORNode(
                    node_id=f"exercise_{exercise.exercise_id}",
                    node_type=NodeType.LEAF,
                    value=exercise,
                    cost=exercise.calculate_total_calories(),
                    solved=True,  # Exercises are achievable
                    metadata={
                        "exercise_id": exercise.exercise_id,
                        "name": exercise.name,
                        "difficulty": exercise.difficulty
                    }
                )
                group_node.add_child(exercise_node)
        
        tree = ExerciseAlternativeTree(root)
        return tree
    
    def get_exercise_alternatives(self, category: str) -> List[Exercise]:
        """
        Get all exercise alternatives for a category.
        
        Args:
            category: The exercise category
            
        Returns:
            List of alternative exercises
            
        Time Complexity: O(n)
        Space Complexity: O(k) where k is alternatives
        """
        group_id = f"group_{category}"
        group_node = self.get_node(group_id)
        
        if not group_node:
            return []
        
        return [
            child.value for child in group_node.children 
            if isinstance(child.value, Exercise)
        ]


# Example usage and testing
if __name__ == "__main__":
    # Example: Create a simple workout alternative tree
    root = ANDORNode("workout", NodeType.AND, "Complete Workout")
    
    # Warmup phase (OR - choose one)
    warmup = ANDORNode("warmup", NodeType.OR, "Warmup")
    warmup.add_child(ANDORNode("w1", NodeType.LEAF, "Jumping Jacks", cost=5, solved=True))
    warmup.add_child(ANDORNode("w2", NodeType.LEAF, "Dynamic Stretching", cost=4, solved=True))
    root.add_child(warmup)
    
    # Main exercise (OR - choose one)
    main = ANDORNode("main", NodeType.OR, "Main Exercise")
    main.add_child(ANDORNode("m1", NodeType.LEAF, "Squats", cost=10, solved=True))
    main.add_child(ANDORNode("m2", NodeType.LEAF, "Lunges", cost=12, solved=True))
    root.add_child(main)
    
    # Create tree and solve
    tree = ANDORTree(root)
    is_solved = tree.solve_tree()
    
    print(f"Tree solved: {is_solved}")
    print(f"\nTree structure:\n{tree.visualize()}")
    
    if is_solved:
        solution = tree.get_solution()
        print(f"\nSolution nodes: {[n.node_id for n in solution]}")
        print(f"Solution cost: {root.get_solution_cost()}")
