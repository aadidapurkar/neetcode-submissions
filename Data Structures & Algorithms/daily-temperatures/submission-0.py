class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = []
        for i, t in enumerate(temperatures):
            flag = False
            for j in range(i+1, len(temperatures)):
                if temperatures[j] > t:
                    res.append(j-i)
                    flag = True
                    break
            res.append(0) if flag == False else None
        return res 
