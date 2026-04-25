class Solution:
    def isValid(self, s: str) -> bool:
        stack, opening, closing = [], {"(":")","{":"}","[":"]"}, {"]":"[","}":"{",")":"("}
        for x in s:
            if x in closing:
                if len(stack) < 1:
                    return False
                print(f"{x} in closing")
                a = stack.pop(-1)
                corresponding = closing[x]
                if a != corresponding:
                    return False
            else:
                print(f"{x} not in closing")
                stack.append(x)
        if len(stack) == 0:
            return True
        else:
            return False