import time
from maze import Maze
from bfs import bfs # type: ignore
from astar import astar # type: ignore
from idastar import idastar # type: ignore
from smastar import smastar # type: ignore

def run_benchmark():
    #'S' = Start, 'E' = Goal, '1' = Wall, '0' = Path
    grid = [
        ['S', '0', '0', '0', '0', '0', '0', '0', '0', '0'],
        ['0', '1', '1', '1', '1', '1', '1', '1', '1', '0'],
        ['0', '0', '0', '0', '0', '0', '0', '0', '1', '0'],
        ['1', '1', '1', '1', '1', '1', '1', '0', '1', '0'],
        ['0', '0', '0', '0', '0', '0', '0', '0', '1', '0'],
        ['0', '1', '1', '1', '1', '1', '1', '1', '1', '0'],
        ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0'],
        ['1', '1', '1', '1', '1', '1', '1', '1', '1', '0'],
        ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0'],
        ['0', '1', '1', '1', '1', '1', '1', '1', '1', 'E']
    ]

    maze = Maze(grid)
    
    algorithms = [
        (bfs, "BFS", {}),
        (astar, "A*", {}),
        (idastar, "IDA*", {}),
        (smastar, "SMA* (Limit 50)", {"memory_limit": 50}),
        (smastar, "SMA* (Limit 25)", {"memory_limit": 25})
    ]

    print(f"{'Algorithm':<20} | {'Path':<6} | {'Nodes Exp.':<10} | {'Max Mem':<8} | {'Time (ms)':<10}")
    print("-" * 65)

    for func, name, params in algorithms:
        start_time = time.perf_counter()
        
        path, nodes, mem = func(maze, **params) #execute function with optional parameters
        
        end_time = time.perf_counter()
        duration = (end_time - start_time) * 1000 #convert to ms
        
        path_len = len(path) if path else "N/A"
        
        print(f"{name:<20} | {path_len:<6} | {nodes:<10} | {mem:<8} | {duration:<10.2f}")

if __name__ == "__main__":
    run_benchmark()