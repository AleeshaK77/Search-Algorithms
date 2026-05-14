import math

def manhattan(state, goal):
    """
    Standard heuristic for 4-way movement.
    Sum of absolute differences of coordinates.
    """
    row_1, column_1 = state
    row_2, column_2 = goal
    return abs(row_1 - row_2) + abs(column_1 - column_2)

def euclidean(state, goal):
    """
    Straight-line distance. 
    Useful for comparison, though usually expands more nodes than Manhattan.
    """
    row_1, column_1 = state
    row_2, column_2 = goal
    return math.sqrt((row_1 - row_2)**2 + (column_1 - column_2)**2)

def null_heuristic(state, goal):
    """
    Returns 0. 
    When used with A*, this effectively turns it into Uniform Cost Search (BFS).
    """
    return 0