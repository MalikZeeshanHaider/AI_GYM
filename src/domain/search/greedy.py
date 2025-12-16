"""
Greedy Best-First Search Algorithm Implementation.

Greedy Best-First Search is an informed search algorithm that expands nodes
with the lowest heuristic value h(n), estimating proximity to the goal.

Properties:
- Complete: No (can get stuck in loops without graph search)
- Optimal: No (greedy choices may miss better paths)
- Time Complexity: O(b^m) worst case, often much better in practice
- Space Complexity: O(b^m) - stores all generated nodes

Use Case: Fast solutions when heuristic is good, optimality not required.
"""

import sys
import heapq
from typing import Optional, Set, List, Tuple
from datetime import datetime

from .search_problem import SearchProblem, SearchSolution
from ..models.search_node import SearchNode
from ..models.state import State


class GreedyBestFirstSearch:
    """
    Greedy Best-First Search algorithm implementation.
    
    Greedy search expands nodes that appear closest to the goal according
    to the heuristic function h(n). It uses a priority queue ordered by
    heuristic value.
    
    Algorithm:
    1. Initialize priority queue with initial node (ordered by h(n))
    2. While queue is not empty:
       a. Pop node with lowest heuristic value
       b. If node is goal, return solution
       c. Expand node and add successors to queue
    3. If queue becomes empty, return failure
    
    Time Complexity: O(b^m)
    - b = branching factor
    - m = maximum depth
    - Can be much better with good heuristic
    - Worst case similar to DFS without heuristic guidance
    
    Space Complexity: O(b^m)
    - Stores all generated nodes
    - Similar to other search algorithms
    """
    
    def __init__(self, use_graph_search: bool = True):
        """
        Initialize Greedy Best-First Search algorithm.
        
        Args:
            use_graph_search: If True, use graph search (avoid revisiting states)
                            If False, use tree search (may revisit states)
                            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._use_graph_search = use_graph_search
        self._algorithm_name = "Greedy Best-First Search"
        self._search_strategy = "Graph Search" if use_graph_search else "Tree Search"
    
    def search(
        self, 
        problem: SearchProblem,
        max_iterations: Optional[int] = None,
        max_depth: Optional[int] = None
    ) -> SearchSolution:
        """
        Execute Greedy Best-First Search to find a solution.
        
        Args:
            problem: The search problem to solve
            max_iterations: Maximum number of nodes to explore (None = unlimited)
            max_depth: Maximum depth to explore (None = unlimited)
            
        Returns:
            SearchSolution containing the result
            
        Time Complexity: O(b^m)
        - Best case: O(b) if heuristic leads directly to goal
        - Worst case: O(b^m) if heuristic misleads search
        - Typically much better than uninformed search with good heuristic
        
        Space Complexity: O(b^m)
        - Priority queue can contain many nodes
        - Explored set (for graph search) can be large
        """
        start_time = datetime.now()
        
        # Initialize metrics
        nodes_explored = 0
        max_frontier_size = 0
        
        # Create initial node
        initial_node = problem.create_initial_node()
        
        # Initialize priority queue (min-heap ordered by heuristic cost)
        # Format: (heuristic_cost, counter, node)
        # Counter ensures FIFO ordering for equal heuristics
        counter = 0
        frontier: List[Tuple[float, int, SearchNode]] = []
        heapq.heappush(frontier, (initial_node.heuristic_cost, counter, initial_node))
        counter += 1
        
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
            
            # Pop node with lowest heuristic value
            heuristic_value, _, node = heapq.heappop(frontier)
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
                if node.state in explored:
                    continue
                explored.add(node.state)
                memory_usage += sys.getsizeof(node.state)
            
            # Expand node
            successors = problem.expand(node)
            
            # Add successors to priority queue
            for successor in successors:
                # Graph search: skip if already explored
                if self._use_graph_search and successor.state in explored:
                    continue
                
                heapq.heappush(frontier, (successor.heuristic, counter, successor))
                counter += 1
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
        Get detailed information about the Greedy Best-First Search algorithm.
        
        Returns:
            Formatted string with algorithm properties and characteristics
        """
        return """
        Greedy Best-First Search
        ========================
        
        Type: Informed Search Algorithm
        
        Properties:
        -----------
        - Complete: NO (can get stuck in loops without graph search)
        - Optimal: NO (greedy choices may miss better paths)
        - Time Complexity: O(b^m) worst case, often much better
        - Space Complexity: O(b^m)
        
        Where:
        - b = branching factor
        - m = maximum depth
        - Performance heavily depends on heuristic quality
        
        Characteristics:
        ---------------
        - Uses priority queue ordered by heuristic h(n)
        - Expands nodes that appear closest to goal
        - Ignores path cost g(n) - purely greedy
        - Fast when heuristic is accurate
        - Can be misled by poor heuristic
        
        Best Use Cases:
        --------------
        - Need fast solutions (not necessarily optimal)
        - Good heuristic available
        - Memory not heavily constrained
        - Optimality less important than speed
        
        Limitations:
        -----------
        - Not complete (may loop infinitely without graph search)
        - Not optimal (greedy choice can miss better paths)
        - Performance depends entirely on heuristic quality
        - Can explore wrong direction if heuristic misleads
        
        Heuristic Function h(n):
        -----------------------
        - Estimates cost from node n to goal
        - Should be domain-specific and informed
        - Does NOT need to be admissible (can overestimate)
        - Better heuristic = better performance
        
        Example Heuristics:
        ------------------
        - Fitness: Gap between current and target fitness level
        - Workout: Remaining exercises needed for complete plan
        - Distance: Straight-line distance to goal (navigation)
        - Difference: Sum of differences in goal attributes
        
        Comparison with Other Algorithms:
        --------------------------------
        - vs UCS: Greedy uses h(n), UCS uses g(n)
        - vs A*: A* = Greedy + cost awareness (f = g + h)
        - vs BFS: Greedy has heuristic guidance, BFS blind
        - vs DFS: Both depth-first, but Greedy ordered by heuristic
        
        Algorithm Behavior:
        ------------------
        - Priority: h(n) = estimated cost to goal
        - Queue: Min-heap (priority queue) for O(log n) operations
        - Goal Test: When expanding node (standard)
        - Explores: Nodes that appear closest to goal first
        
        When Greedy Works Well:
        ----------------------
        - Heuristic accurately reflects goal proximity
        - Search space has clear direction to goal
        - Local minima are rare or shallow
        - Speed more important than optimality
        
        When Greedy Fails:
        -----------------
        - Poor heuristic (random or constant)
        - Local minima trap the search
        - Optimal path has temporarily high h(n)
        - Graph has cycles and no cycle detection
        
        Relationship to A*:
        ------------------
        - Greedy: f(n) = h(n) (ignores path cost)
        - A*: f(n) = g(n) + h(n) (balances cost and heuristic)
        - Greedy is faster but not optimal
        - A* is optimal (with admissible h) but slower
        
        Graph Search Importance:
        -----------------------
        - Critical for completeness
        - Prevents infinite loops
        - Tracks explored states
        - Essential for graphs with cycles
        """


# Example usage and testing
if __name__ == "__main__":
    print(GreedyBestFirstSearch.get_algorithm_info())
