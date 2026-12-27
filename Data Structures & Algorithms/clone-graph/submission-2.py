"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}

        def dfs(n):
            if n in oldToNew:
                return oldToNew[n]

            copy = Node(n.val) 
            oldToNew[n] = copy

            for nei in n.neighbors:
                copy.neighbors.append(dfs(nei))

            return copy 

        if not node:
            return None     

        return dfs(node)             
        
        