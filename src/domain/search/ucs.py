"""
Uniform Cost Search (UCS) Algorithm Implementation.

UCS is an uninformed search algorithm that expands nodes in order of their
path cost. It uses a priority queue ordered by g(n) = path cost from start.

Properties:
- Complete: Yes (if step cost ≥ ε > 0)
- Optimal: Yes (finds minimum-cost solution)
- Time Complexity: O(b^(1+⌊C*/ε⌋)) where C* is optimal cost, ε is min step cost
- Space Complexity: O(b^(1+⌊C*/ε⌋))

Use Case: Finding minimum-cost path when action costs vary.
"""

import sys
import heapq
from typing import Optional, Set, List, Tuple
from datetime import datetime

from .search_problem import SearchProblem, SearchSolution
from ..models.search_node import SearchNode
from ..models.state import State


class UniformCostSearch:
    """
    Uniform Cost Search algorithm implementation.
    
    UCS is a variant of Dijkstra's algorithm that always expands the node
    with the lowest path cost g(n). It uses a priority queue ordered by
    cumulative path cost.
    
    Algorithm:
    1. Initialize priority queue with initial node (ordered by path cost)
    2. While queue is not empty:
       a. Pop node with lowest path cost
       b. If node is goal, return solution
       c. If not explored (graph search), expand node
       d. Add successors to queue with updated costs
    3. If queue becomes empty, return failure
    
    Time Complexity: O(b^(1+⌊C*/ε⌋))
    - C* = cost of optimal solution
    - ε = minimum step cost
    - Explores all nodes with g(n) < C*
    
    Space Complexity: O(b^(1+⌊C*/ε⌋))
    - Stores all generated nodes with cost < C*
    """
    
    def __init__(self, use_graph_search: bool = True):
        """
        Initialize UCS algorithm.
        
        Args:
            use_graph_search: If True, use graph search (avoid revisiting states)
                            If False, use tree search (may revisit states)
                            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._use_graph_search = use_graph_search
        self._algorithm_name = "Uniform Cost Search (UCS)"
        self._search_strategy = "Graph Search" if use_graph_search else "Tree Search"
    
    def search(
        self, 
        problem: SearchProblem,
        max_iterations: Optional[int] = None,
        max_cost: Optional[float] = None
    ) -> SearchSolution:
        """
        Execute UCS to find a solution to the search problem.
        
        Args:
            problem: The search problem to solve
            max_iterations: Maximum number of nodes to explore (None = unlimited)
            max_cost: Maximum path cost to explore (None = unlimited)
            
        Returns:
            SearchSolution containing the result
            
        Time Complexity: O(b^(1+⌊C*/ε⌋))
        - Best case: O(b) if goal is immediately reachable with min cost
        - Worst case: O(b^d) if all costs are equal
        - Explores nodes in order of increasing path cost
        
        Space Complexity: O(b^(1+⌊C*/ε⌋))
        - Priority queue can contain many nodes
        - Explored set (for graph search) can be large
        """
        start_time = datetime.now()
        
        # Initialize metrics
        nodes_explored = 0
        max_frontier_size = 0
        
        # Create initial node
        initial_node = problem.create_initial_node()
        
        # Initialize priority queue (min-heap ordered by path cost)
        # Format: (path_cost, counter, node)
        # Counter ensures FIFO ordering for equal costs
        counter = 0
        frontier: List[Tuple[float, int, SearchNode]] = []
        heapq.heappush(frontier, (initial_node.path_cost, counter, initial_node))
        counter += 1
        
        # Initialize explored set for graph search
        # Store state -> best_cost mapping to handle revisits with better costs
        explored: dict[State, float] = {} if self._use_graph_search else None
        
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
            
            # Pop node with lowest path cost
            path_cost, _, node = heapq.heappop(frontier)
            nodes_explored += 1
            
            # Check cost limit
            if max_cost is not None and path_cost > max_cost:
                continue
            
            # Goal test (test when popping, not when generating)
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
            
            # Graph search: skip if already explored with equal or better cost
            if self._use_graph_search:
                if node.state in explored and explored[node.state] <= node.path_cost:
                    continue
                explored[node.state] = node.path_cost
                memory_usage += sys.getsizeof(node.state)
            
            # Expand node
            successors = problem.expand(node)
            
            # Add successors to priority queue
            for successor in successors:
                # Graph search: only add if not explored or found better path
                if self._use_graph_search:
                    if successor.state in explored and explored[successor.state] <= successor.path_cost:
                        continue
                
                heapq.heappush(frontier, (successor.path_cost, counter, successor))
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
        Get detailed information about the UCS algorithm.
        
        Returns:
            Formatted string with algorithm properties and characteristics
        """
        return """
        Uniform Cost Search (UCS)
        =========================
        
        Type: Uninformed Search Algorithm
        
        Properties:
        -----------
        - Complete: YES (if step cost ≥ ε > 0)
        - Optimal: YES (finds minimum-cost solution)
        - Time Complexity: O(b^(1+⌊C*/ε⌋))
        - Space Complexity: O(b^(1+⌊C*/ε⌋))
        
        Where:
        - b = branching factor
        - C* = cost of optimal solution
        - ε = minimum step cost (must be > 0)
        
        Characteristics:
        ---------------
        - Uses priority queue ordered by path cost g(n)
        - Expands nodes in order of increasing path cost
        - Guarantees optimal solution (minimum cost)
        - Goal test performed when node is expanded (not generated)
        - Handles non-uniform action costs
        
        Best Use Cases:
        --------------
        - Finding minimum-cost solution
        - Non-uniform action costs
        - When optimality is required
        - No good heuristic available
        
        Limitations:
        -----------
        - Explores all directions equally (no heuristic guidance)
        - Can be slow if optimal solution has high cost
        - Higher space complexity than DFS
        - May explore many nodes before finding goal
        
        Comparison with Other Algorithms:
        --------------------------------
        - vs BFS: BFS is special case of UCS with uniform costs
        - vs DFS: UCS guarantees optimality, DFS doesn't
        - vs Greedy: UCS considers path cost, Greedy uses heuristic
        - vs A*: A* = UCS + heuristic guidance (more efficient)
        
        Algorithm Details:
        -----------------
        - Priority: g(n) = path cost from start to node n
        - Queue: Min-heap (priority queue) for O(log n) operations
        - Goal Test: When expanding node (ensures optimality)
        - Revisits: May revisit states with better costs (graph search)
        
        Optimality Proof:
        ----------------
        - Expands nodes in order of increasing g(n)
        - When goal is expanded, all cheaper paths already explored
        - Therefore, first goal expanded has minimum cost
        - Requires positive step costs (no negative cycles)
        
        Relationship to Dijkstra's Algorithm:
        ------------------------------------
        - UCS is Dijkstra's algorithm for implicit graphs
        - Both find shortest path in weighted graphs
        - Dijkstra: explicit graph, all nodes known
        - UCS: implicit graph, nodes generated on-the-fly
        
        Graph Search Enhancement:
        ------------------------
        - Tracks best cost to each explored state
        - Updates if better path found
        - Prevents redundant exploration
        - Critical for optimality with revisits
        """


# Example usage and testing
if __name__ == "__main__":
    print(UniformCostSearch.get_algorithm_info())
