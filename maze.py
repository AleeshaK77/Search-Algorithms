import numpy as np # type: ignore

class Maze:
    def __init__(self, grid):
        """
        grid: A 2D list or numpy array where:
              0 = empty path
              1 = wall
              S = start
              E = goal
        """
        self.grid = np.array(grid)
        self.rows, self.columns = self.grid.shape
        self.start = self._find_position('S')
        self.goal = self._find_position('E')

    def _find_position(self, char):
        result = np.where(self.grid == char)
        if len(result[0]) > 0:
            return (int(result[0][0]), int(result[1][0]))
        return None

    def is_wall(self, state):
        row, column = state
        return self.grid[row, column] == '1'

    def get_neighbors(self, state):
        """Returns reachable neighbors (Up, Down, Left, Right)"""
        row, column = state
        results = []
        # Possible movements: North, South, West, East
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            new_row, new_column = row + dr, column + dc
            if 0 <= new_row < self.rows and 0 <= new_column < self.columns:
                if self.grid[new_row, new_column] != '1':
                    results.append((new_row, new_column))
        return results

    def display(self, path = None):
        """Prints the maze to console. If path is provided, marks it with '.'"""
        display_grid = self.grid.copy()
        if path:
            for node in path:
                if node != self.start and node != self.goal:
                    display_grid[node[0], node[1]] = '.'
        
        for row in display_grid:
            print(" ".join(row))

        
