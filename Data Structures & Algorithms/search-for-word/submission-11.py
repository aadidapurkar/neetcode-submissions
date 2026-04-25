from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        #print(len(board), len(board[0]))
        startPositions = [(i,j, board[i][j]) for i in range(len(board)) for j in range(len(board[0]))]
        for pos in startPositions:
            wordCpy = word
            if word[0] == pos[2]:
                #print(f"Detected first char match {word[0]}")
                pass
            else:
                #print(f"First char mismatch")
                continue
            res = self.tryFind(wordCpy, board, pos, set())
            if res == True:
                return True
        return False

    def tryFind(self, wordRemainder, board, pos, seen = set()):
        #print(f"Trying to find {wordRemainder} from pos {pos} seen {seen}")
        if pos in seen:
            #print(f"\t\t Already using {pos} in answer so cant check it")
            return False
        if len(wordRemainder) == 0:
            #print(f"\t\tFinished remainder")
            return True

        if pos[2] == wordRemainder[0]:
            #print(f"\t\tRemainder match")
            seen.add(pos)
            wordRemainder = wordRemainder[1:len(wordRemainder)]
            if len(wordRemainder) == 0:
                return True
        else:
            #print(f"\t\tRemainder mismatch")
            return False
        neighbours = self.findNeighbours(pos, len(board), len(board[0]))
        #print(f"\t\t neigbhours {neighbours}")
        results = []
        for n in neighbours:
            newPos = (n[0], n[1], board[n[0]][n[1]])
            #self.tryFind(wordRemainder, board, newPos)
            results.append(self.tryFind(wordRemainder, board, newPos, seen.copy()))
        if True in results:
            return True

    def findNeighbours(self, p, r, c):
        i, j  = p[0], p[1]
        ns = list(filter(
            lambda t: t[0] >= 0 and t[1] >= 0 and t[0] < r and t[1] < c
            ,
            [
            (i-1, j),
            (i+1, j),
            (i, j-1),
            (i,j+1)
            ]
        ))
        return ns

s = Solution()
#print(s.exist([["A","B","C","E"], ["S","F","E","S"], ["A","D","E","E"]], "ABCESEEEFS"))
print(s.exist([["a","a","a","a"],["a","a","a","a"],["a","a","a","a"]], "aaaaaaaaaaaaa"))