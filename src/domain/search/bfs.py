"""
Breadth-First Search (BFS) Algorithm Implementation.

BFS is an uninformed search algorithm that explores all nodes at depth d
before exploring nodes at depth d+1. It uses a FIFO queue for the frontier.

Properties:
- Complete: Yes (if branching factor is finite)
- Optimal: Yes (if all step costs are equal)
- Time Complexity: O(b^d) where b=branching factor, d=depth
- Space Complexity: O(b^d) - stores all nodes at current level

Use Case: Finding shortest path when all actions have equal cost.
"""

import sys
from collections import deque
from typing import Optional, Set
from datetime import datetime

from .search_problem import SearchProblem, SearchSolution
from ..models.search_node import SearchNode
from ..models.state import State


class BreadthFirstSearch:
    """
    Breadth-First Search algorithm implementation.
    
    BFS explores the search space level by level, using a FIFO queue
    to ensure nodes are expanded in the order they are discovered.
    
    Algorithm:
    1. Initialize frontier with initial node (FIFO queue)
    2. While frontier is not empty:
       a. Dequeue the shallowest node
       b. If node is goal, return solution
       c. Expand node and enqueue all successors
    3. If frontier becomes empty, return failure
    
    Time Complexity: O(b^d)
    - b = branching factor (avg. number of successors per node)
    - d = depth of shallowest goal node
    
    Space Complexity: O(b^d)
    - Must store all nodes at the deepest level
    """
    
    def __init__(self, use_graph_search: bool = True):
        """
        Initialize BFS algorithm.
        
        Args:
            use_graph_search: If True, use graph search (avoid revisiting states)
                            If False, use tree search (may revisit states)
                            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._use_graph_search = use_graph_search
        self._algorithm_name = "Breadth-First Search (BFS)"
        self._search_strategy = "Graph Search" if use_graph_search else "Tree Search"
    
    def search(
        self, 
        problem: SearchProblem,
        max_iterations: Optional[int] = None,
        max_depth: Optional[int] = None
    ) -> SearchSolution:
        """
        Execute BFS to find a solution to the search problem.
        
        Args:
            problem: The search problem to solve
            max_iterations: Maximum number of nodes to explore (None = unlimited)
            max_depth: Maximum depth to explore (None = unlimited)
            
        Returns:
            SearchSolution containing the result
            
        Time Complexity: O(b^d)
        - Best case: O(b) if goal is at depth 1
        - Worst case: O(b^d) if goal is at maximum depth
        - Average case: O(b^d)
        
        Space Complexity: O(b^d)
        - Frontier can contain all nodes at the deepest level
        - Explored set (for graph search) can contain O(b^d) nodes
        """
        start_time = datetime.now()
        
        # Initialize metrics
        nodes_explored = 0
        max_frontier_size = 0
        
        # Create initial node
        initial_node = problem.create_initial_node()
        
        # Initialize frontier as FIFO queue (deque for O(1) operations)
        frontier = deque([initial_node])
        
        # Initialize explored set for graph search
        explored: Set[State] = set() if self._use_graph_search else None
        
        # Track memory usage (approximate)
        memory_usage = sys.getsizeof(frontier)
        if explored is not None:
            memory_usage += sys.getsizeof(explored)
        
        # Main search loop
        while frontier:
            # Update metrics
            max_frontier_size = max(max_frontier_size, len(frontier))
            
            # Check iteration limit
            if max_iterations is not None and nodes_explored >= max_iterations:
                break
            
            # Dequeue the shallowest node (FIFO)
            node = frontier.popleft()
            nodes_explored += 1
            
            # Check depth limit
            if max_depth is not None and node.depth > max_depth:
                continue
            
            # Goal test
            if problem.is_goal(node.state):
                # Solution found!
                execution_time = (datetime.now() - start_time).total_seconds() * 1000
                return SearchSolution(
                    success=True,
                    goal_node=node,
                    path=problem.get_solution(node),
                    path_cost=node.path_cost,
                    nodes_explored=nodes_explored,
                    max_frontier_size=max_frontier_size,
                    execution_time_ms=execution_time,
                    algorithm_name=self._algorithm_name,
                    search_strategy=self._search_strategy,
                    memory_usage_bytes=memory_usage
                )
            
            # Add to explored set (graph search only)
            if self._use_graph_search:
                explored.add(node.state)
                memory_usage += sys.getsizeof(node.state)
            
            # Expand node
            successors = problem.expand(node)
            
            # Add successors to frontier
            for successor in successors:
                # Graph search: skip if already explored or in frontier
                if self._use_graph_search:
                    if successor.state in explored:
                        continue
                    # Check if state is already in frontier
                    if any(n.state == successor.state for n in frontier):
                        continue
                
                frontier.append(successor)
                memory_usage += sys.getsizeof(successor)
        
        # No solution found
        execution_time = (datetime.now() - start_time).total_seconds() * 1000
        return SearchSolution(
            success=False,
            goal_node=None,
            path=[],
            path_cost=float('inf'),
            nodes_explored=nodes_explored,
            max_frontier_size=max_frontier_size,
            execution_time_ms=execution_time,
            algorithm_name=self._algorithm_name,
            search_strategy=self._search_strategy,
            memory_usage_bytes=memory_usage
        )
    
    def __str__(self) -> str:
        """String representation of the algorithm."""
        return f"{self._algorithm_name} ({self._search_strategy})"
    
    @staticmethod
    def get_algorithm_info() -> str:
        """
        Get detailed information about the BFS algorithm.
        
        Returns:
            Formatted string with algorithm properties and characteristics
        """
        return """
        Breadth-First Search (BFS)
        ==========================
        
        Type: Uninformed Search Algorithm
        
        Properties:
        -----------
        - Complete: YES (if branching factor b is finite)
        - Optimal: YES (if all step costs are equal/uniform)
        - Time Complexity: O(b^d)
        - Space Complexity: O(b^d)
        
        Where:
        - b = branching factor (average number of successors per node)
        - d = depth of shallowest goal node
        
        Characteristics:
        ---------------
        - Uses FIFO queue for frontier management
        - Explores nodes level by level
        - Guarantees shortest path when costs are uniform
        - High memory usage (stores entire levels)
        - Optimal for finding minimum-depth solutions
        
        Best Use Cases:
        --------------
        - Finding shortest path (minimum actions)
        - Shallow goal nodes
        - Equal action costs
        - Memory is not a constraint
        
        Limitations:
        -----------
        - Exponential space complexity
        - Inefficient for deep search spaces
        - Doesn't consider path costs (if non-uniform)
        - May explore many irrelevant nodes
        
        Comparison with DFS:
        -------------------
        - BFS: Explores breadth-wise, optimal for shallow goals
        - DFS: Explores depth-wise, better memory efficiency
        
        Graph Search vs Tree Search:
        ---------------------------
        - Graph Search: Tracks explored states (no revisits)
        - Tree Search: May revisit states (simpler, more memory for deep trees)
        """


# Example usage and testing
if __name__ == "__main__":
    print(BreadthFirstSearch.get_algorithm_info())
