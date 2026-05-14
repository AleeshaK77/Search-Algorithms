import heapq
from node import Node
from heuristics import manhattan

def smastar(maze, memory_limit=50):
    start_h = manhattan(maze.start, maze.goal)
    root = Node(maze.start, heuristic=start_h)
    
    nodes_in_memory = {maze.start: root} #dictionary to act as memory "slots"
    # The frontier only contains nodes that are leaves in our current memory tree
    frontier = [root] #froniter only contains nodes that are leaves in our current memory tree
    
    nodes_expanded = 0

    while frontier:
        #standard a* behavior: pick the best node
        frontier.sort() #use f-cost, then tie-break with -g (deeper is better)
        node = frontier.pop(0)

        if node.state == maze.goal:
            return node.solution(), nodes_expanded, len(nodes_in_memory)

        # 2. Expansion
        neighbors = maze.get_neighbors(node.state)
        children = []
        for state in neighbors:
            if node.parent and state == node.parent.state:
                continue
            
            g = node.g + 1
            h = manhattan(state, maze.goal)
            f = max(node.f, g + h) #monotonic f-value
            
            if state in nodes_in_memory:
                child = nodes_in_memory[state]
                if g < child.g: #if better path found, update it
                    child.g = g
                    child.f = f
                    child.parent = node
            else:
                if len(nodes_in_memory) >= memory_limit: #memory management: if full, prune the worst leaf before adding
                    if not frontier: 
                        continue #nowhere to go, memory is choked
                    
                    frontier.sort()
                    worst = frontier.pop() #remove the highest f-value leaf
                    if worst.state in nodes_in_memory:
                        del nodes_in_memory[worst.state]
                
                child = Node(state, parent=node, path_cost=g, heuristic=h)
                child.f = f
                nodes_in_memory[state] = child
                frontier.append(child)
            
            children.append(child)

        if children: #sma* back-propagation
            node.f = min(c.f for c in children)  #parent inherits the best child's f-value
            if node.f < float('inf'):  #if the parent still has potentially better paths, re-add to frontier
                frontier.append(node) 
        else:
            node.f = float('inf') #trap node

        nodes_expanded += 1
        
        
        if nodes_expanded > 2000: #emergency break for cpu
            return None, nodes_expanded, len(nodes_in_memory)

    return None, nodes_expanded, len(nodes_in_memory)