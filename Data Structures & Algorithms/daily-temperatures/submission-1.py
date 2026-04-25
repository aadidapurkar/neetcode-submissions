class Solution:
    def dailyTemperatures(self, t: List[int]) -> List[int]:
        res, stack, currI = [None for i in range(len(t))], [(t[0], 0)], 1
        while stack:
            print(f"Stack {stack} currI {currI} res {res}")
            if currI < len(t):
                print(f"\t\t currI within bounds")
                top = stack[-1]
                print(f"\t\t top {top}")
                while top and t[currI] > top[0]:
                    print(f"\t\t found greater than top of stack @ idx {currI}")
                    poppedTemp, poppedI = stack.pop(-1)
                    print(f"\t\t popped temp {poppedTemp} @ idx {poppedI}, setting res[{poppedI}] to {currI - poppedI}")
                    res[poppedI] = currI - poppedI
                    top = stack[-1] if stack else None
                else:
                    print(f"\t\t curr t is not greater than top of stack")
                stack.append((t[currI], currI))
                currI += 1
            else:
                print(f"\t\t currI not within bounds")
                poppedTemp, poppedI = stack.pop(-1)
                res[poppedI] = 0
                
        return res