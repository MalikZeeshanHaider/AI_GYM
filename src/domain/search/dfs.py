"""
Depth-First Search (DFS) Algorithm Implementation.

DFS is an uninformed search algorithm that explores as far as possible
along each branch before backtracking. It uses a LIFO stack for the frontier.

Properties:
- Complete: No (can get stuck in infinite depth)
- Optimal: No (finds first solution, not necessarily best)
- Time Complexity: O(b^m) where b=branching factor, m=maximum depth
- Space Complexity: O(bm) - only stores single path + siblings

Use Case: When memory is limited and depth is bounded.
"""

import sys
from typing import Optional, Set
from datetime import datetime

from .search_problem import SearchProblem, SearchSolution
from ..models.search_node import SearchNode
from ..models.state import State


class DepthFirstSearch:
    """
    Depth-First Search algorithm implementation.
    
    DFS explores the search space by going as deep as possible along each
    branch before backtracking. Uses a LIFO stack for frontier management.
    
    Algorithm:
    1. Initialize frontier with initial node (LIFO stack)
    2. While frontier is not empty:
       a. Pop the deepest node
       b. If node is goal, return solution
       c. Expand node and push all successors
    3. If frontier becomes empty, return failure
    
    Time Complexity: O(b^m)
    - b = branching factor
    - m = maximum depth of search tree
    - Can be infinite if m is unbounded
    
    Space Complexity: O(bm)
    - Only needs to store path from root to current node
    - Much better than BFS for deep search spaces
    """
    
    def __init__(self, use_graph_search: bool = True, max_depth: Optional[int] = None):
        """
        Initialize DFS algorithm.
        
        Args:
            use_graph_search: If True, use graph search (avoid revisiting states)
                            If False, use tree search (may revisit states)
            max_depth: Maximum depth to explore (prevents infinite loops)
                      None = unlimited (dangerous without cycle detection)
                      
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._use_graph_search = use_graph_search
        self._max_depth = max_depth
        self._algorithm_name = "Depth-First Search (DFS)"
        self._search_strategy = "Graph Search" if use_graph_search else "Tree Search"
    
    def search(
        self, 
        problem: SearchProblem,
        max_iterations: Optional[int] = None,
        depth_limit: Optional[int] = None
    ) -> SearchSolution:
        """
        Execute DFS to find a solution to the search problem.
        
        Args:
            problem: The search problem to solve
            max_iterations: Maximum number of nodes to explore (None = unlimited)
            depth_limit: Maximum depth to explore (overrides instance max_depth)
            
        Returns:
            SearchSolution containing the result
            
        Time Complexity: O(b^m)
        - Best case: O(b) if goal is at depth 1
        - Worst case: O(b^m) if goal is at maximum depth
        - Can be infinite if no depth limit
        
        Space Complexity: O(bm)
        - Much more memory efficient than BFS
        - Only stores current path and unexplored siblings
        """
        start_time = datetime.now()
        
        # Use provided depth limit or instance default
        effective_depth_limit = depth_limit if depth_limit is not None else self._max_depth
        
        # Initialize metrics
        nodes_explored = 0
        max_frontier_size = 0
        
        # Create initial node
        initial_node = problem.create_initial_node()
        
        # Initialize frontier as LIFO stack (list with append/pop)
        frontier = [initial_node]
        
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
            
            # Pop the deepest node (LIFO)
            node = frontier.pop()
            nodes_explored += 1
            
            # Check depth limit
            if effective_depth_limit is not None and node.depth > effective_depth_limit:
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
            
            # Add successors to frontier in reverse order
            # (so they are popped in original order)
            for successor in reversed(successors):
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
        depth_info = f", max_depth={self._max_depth}" if self._max_depth else ""
        return f"{self._algorithm_name} ({self._search_strategy}{depth_info})"
    
    @staticmethod
    def get_algorithm_info() -> str:
        """
        Get detailed information about the DFS algorithm.
        
        Returns:
            Formatted string with algorithm properties and characteristics
        """
        return """
        Depth-First Search (DFS)
        ========================
        
        Type: Uninformed Search Algorithm
        
        Properties:
        -----------
        - Complete: NO (can get stuck in infinite depth without limit)
        - Optimal: NO (returns first solution found, not best)
        - Time Complexity: O(b^m)
        - Space Complexity: O(bm)
        
        Where:
        - b = branching factor (average number of successors per node)
        - m = maximum depth of search tree
        
        Characteristics:
        ---------------
        - Uses LIFO stack for frontier management
        - Explores as deep as possible before backtracking
        - Very memory efficient compared to BFS
        - May find suboptimal solutions
        - Can get trapped in infinite branches without depth limit
        
        Best Use Cases:
        --------------
        - Memory-constrained environments
        - Deep search spaces with shallow solutions
        - When any solution is acceptable (not necessarily optimal)
        - State space has many dead ends
        
        Limitations:
        -----------
        - Not complete without depth limit
        - Not optimal (may miss better solutions)
        - Can explore very deep paths unnecessarily
        - May not find shallowest solution
        
        Comparison with BFS:
        -------------------
        - DFS: Depth-wise exploration, memory efficient
        - BFS: Breadth-wise exploration, finds shortest path
        
        Depth-Limited DFS (DLDFS):
        -------------------------
        - Imposes maximum depth limit
        - Makes algorithm complete (if limit >= solution depth)
        - Prevents infinite loops
        - Recommended for most practical applications
        
        Iterative Deepening DFS (IDDFS):
        --------------------------------
        - Combines benefits of BFS and DFS
        - Gradually increases depth limit
        - Complete and optimal like BFS
        - Space efficient like DFS
        
        Graph Search vs Tree Search:
        ---------------------------
        - Graph Search: Tracks explored states (no cycles)
        - Tree Search: May revisit states (simpler, risk of cycles)
        """


# Example usage and testing
if __name__ == "__main__":
    print(DepthFirstSearch.get_algorithm_info())
