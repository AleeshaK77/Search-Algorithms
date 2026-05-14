class Node:
    def __init__(self, state, parent=None, action=None, path_cost=0, heuristic=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.g = path_cost  #cost from start to current node
        self.h = heuristic  #estimated cost to goal
        self.f = self.g + self.h
        
        self.forgotten_f = float('inf') #specific to SMA*: stores the backed-up f-value of forgotten children
        self.depth = 0 if parent is None else parent.depth + 1 #to reconstruct the path easily

    def __lt__(self, other):
        """
        Comparison for the Priority Queue.
        In A*, we want the lowest f-value.
        In case of ties, Russell & Norvig suggest expanding nodes with higher g (deeper).
        """
        if self.f == other.f:
            return self.g > other.g
        return self.f < other.f

    def __repr__(self):
        return f"Node(state={self.state}, f={self.f})"

    def solution(self):
        """Returns the list of states from the root to this node."""
        path = []
        node = self
        while node:
            path.append(node.state)
            node = node.parent
        return path[::-1]