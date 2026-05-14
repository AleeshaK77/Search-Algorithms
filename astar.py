import heapq
from node import Node # type: ignore
from heuristics import manhattan # type: ignore

def astar(maze):
    """
    A* Search implementation.
    Returns: (path, nodes_expanded, max_memory)
    """
    start_node = Node(maze.start, heuristic = manhattan(maze.start, maze.goal))
    
    frontier = [start_node] #priority queue: stores (f_value, node)
    heapq.heapify(frontier) #since node has __lt__, heapq can sort nodes directly
    
    explored = {maze.start: start_node.g} #explored maps state -> cheapest path cost (g) found so far
    
    nodes_expanded = 0
    max_memory = 1

    while frontier:
        max_memory = max(max_memory, len(frontier) + len(explored))
        
        node = heapq.heappop(frontier)
        nodes_expanded += 1

        if node.state == maze.goal:
            return node.solution(), nodes_expanded, max_memory

        for state in maze.get_neighbors(node.state):
            new_g = node.g + 1 #assuming cost per move is 1
            
            if state not in explored or new_g < explored[state]: #if state hasn't been seen or we found a cheaper path to it
                explored[state] = new_g
                h = manhattan(state, maze.goal)
                child = Node(state, parent = node, path_cost = new_g, heuristic = h)
                heapq.heappush(frontier, child)

    return None, nodes_expanded, max_memory