from collections import deque
from node import Node # type: ignore

def bfs(maze):
    """
    Breadth-First Search implementation.
    Returns: (path, nodes_expanded, max_memory)
    """
    start_node = Node(maze.start)
    
    if maze.start == maze.goal: #check if start is goal
        return start_node.solution(), 1, 1

    frontier = deque([start_node]) #frontier is a FIFO queue
    explored = {maze.start} #explored set to keep track of visited states
    
    nodes_expanded = 0
    max_memory = 1

    while frontier:
        max_memory = max(max_memory, len(frontier) + len(explored)) #track maximum size of the frontier for memory comparison
        
        node = frontier.popleft()
        nodes_expanded += 1

        for state in maze.get_neighbors(node.state):
            if state not in explored:
                child = Node(state, parent=node)
                
                if state == maze.goal:
                    return child.solution(), nodes_expanded, max_memory
                
                explored.add(state)
                frontier.append(child)

    return None, nodes_expanded, max_memory #no solution found