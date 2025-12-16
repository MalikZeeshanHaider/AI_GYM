"""
Search algorithms package for gym workout recommendation system.

This package provides various search algorithms and strategies for finding
optimal workout plans:
- Uninformed Search: BFS, DFS, UCS
- Informed Search: Greedy, A*
- Tree Search vs Graph Search strategies
- AND/OR Trees for exercise alternatives
"""

from .search_problem import SearchProblem, SearchSolution
from .bfs import BreadthFirstSearch
from .dfs import DepthFirstSearch
from .ucs import UniformCostSearch
from .greedy import GreedyBestFirstSearch
from .astar import AStarSearch
from .search_strategy import SearchStrategy, TreeSearchStrategy, GraphSearchStrategy
from .and_or_tree import ANDORNode, ANDORTree, ExerciseAlternativeTree

__all__ = [
    'SearchProblem',
    'SearchSolution',
    'BreadthFirstSearch',
    'DepthFirstSearch',
    'UniformCostSearch',
    'GreedyBestFirstSearch',
    'AStarSearch',
    'SearchStrategy',
    'TreeSearchStrategy',
    'GraphSearchStrategy',
    'ANDORNode',
    'ANDORTree',
    'ExerciseAlternativeTree',
]
