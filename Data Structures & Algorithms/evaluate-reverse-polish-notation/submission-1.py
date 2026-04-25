import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            stack.append(token)

            if stack[-1] in "-+*/":
                # operator on topmost, assume below exist 2 operands
                # pop the operators and 2 operands, and combine and surround in brackets
                # push the combined thing back onto the stack
                op = stack.pop(-1)
                rightOperand = int(stack.pop(-1))
                leftOperand = int(stack.pop(-1))
                result = None
                if op == "*":
                    result = operator.mul(leftOperand, rightOperand)
                elif op == "/":
                    result = operator.truediv(leftOperand, rightOperand)
                elif op == "+":
                    result = operator.add(leftOperand, rightOperand)
                elif op == "-":
                    result = operator.sub(leftOperand, rightOperand)
                else:
                    pass
                if result == None:
                    print(f"DEBUG error")
                else:
                    stack.append(result)
        return int(stack[-1])