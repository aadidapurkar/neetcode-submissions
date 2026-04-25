class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        nodes, edges = self.parseGraph(grid)
        uf = UnionFind(nodes)
        for n1, n2 in edges:
            uf.union(n1, n2)
        print(f"DEBUG {uf.par}" )

        reprs = []
        for n, nPar in uf.par.items():
            if n == nPar:
                reprs.append(n)
        return len(reprs)

    def parseGraph(self, grid):
        nodes = set()
        for i, row in enumerate(grid):
            print(f"i {i} row {row}")
            for j, colV in enumerate(row):
                print(f"j {j} colV {colV}")
                if colV == "1":
                    nodes.add((i,j))

        edges = []
        for r,c in nodes:
            print(f" r {r} c {c}")
            possibleNeighbours = [
                (r-1, c),
                (r+1, c),
                (r, c+1),
                (r, c-1)
            ]
            
            possibleNeighbours = list(
                filter(
                    lambda n: 0 <= n[0] < len(grid) and 0 <= n[1] < len(grid[0]),
                    possibleNeighbours
                )
                )
            print(f"possibleNeighbours {possibleNeighbours}")
            for pn in possibleNeighbours:
                if grid[pn[0]][pn[1]] == "1":
                    edges.append(
                        (
                            pn,
                            (r,c)
                        )
                    )
        return nodes, edges

class UnionFind:
    def __init__(self, nodes):
        self.par = {}
        for node in nodes:
            self.par[node] = node
    
    def find(self, n):
        if self.par[n] != n:
            self.par[n] = self.find(self.par[n])
        return self.par[n]
        # while self.par[n] != n:
        #     n = self.par[n]
        # return n
    
    def union(self, n1, n2):
        reprn1 = self.find(n1)
        reprn2 = self.find(n2)
        if reprn1 != reprn2:
            self.par[reprn1] = reprn2