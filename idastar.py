from node import Node # type: ignore
from heuristics import manhattan # type: ignore

def idastar(maze):
    """
    IDA* Search implementation.
    Returns: (path, nodes_expanded, max_memory)
    """
    root = Node(maze.start, heuristic=manhattan(maze.start, maze.goal))
    bound = root.f
    
    total_nodes_expanded = 0 #tracking metrics
    max_memory = 0 #for ida*, max memory is proportional to the max depth (the recursion stack)

    while True:
        #result: path or None
        #t: the new f-limit (the smallest f-value found that exceeded the current limit)
        path, t, nodes_in_stack, nodes_expanded = search(root, 0, bound, maze)
        
        total_nodes_expanded += nodes_expanded
        max_memory = max(max_memory, nodes_in_stack)

        if path is not None:
            return path, total_nodes_expanded, max_memory
        if t == float('inf'):
            return None, total_nodes_expanded, max_memory
        
        bound = t

def search(node, g, bound, maze):
    """Recursive depth-first search limited by f-value."""
    f = g + manhattan(node.state, maze.goal)
    
    if f > bound:
        return None, f, 1, 1
    
    if node.state == maze.goal:
        return node.solution(), bound, 1, 1

    min_val = float('inf')
    nodes_expanded_this_step = 1
    max_stack_depth = 1

    for state in maze.get_neighbors(node.state):
        if any(state == p_state for p_state in node.solution()): #basic cycle prevention for the current branch
            continue
            
        child = Node(state, parent = node, path_cost = g + 1)
        result_path, result_t, result_stack, result_expanded = search(child, g + 1, bound, maze)
        
        nodes_expanded_this_step += result_expanded
        max_stack_depth = max(max_stack_depth, result_stack + 1)

        if result_path is not None:
            return result_path, bound, max_stack_depth, nodes_expanded_this_step
        
        if result_t < min_val:
            min_val = result_t

    return None, min_val, max_stack_depth, nodes_expanded_this_step