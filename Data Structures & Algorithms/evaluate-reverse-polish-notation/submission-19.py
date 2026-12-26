

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        import operator

        # Define the mapping dictionary
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv   # Use operator.floordiv for //
        }

        #trying brute force way first
#         Hint 1
# A brute force solution would involve repeatedly finding an operator + - * / in the array and modifying the array by computing the result for that operator and two operands to its left. This would be an O(n^2) solution. Can you think of a better way? Maybe we can use a data structure to handle operations efficiently.
        result=[]
        result.append(int(tokens[0]))
        for i in range(len(tokens)):
            if tokens[i] not in ('+','-','/','*'):
                result.append(int(tokens[i]))
            else:
                b= result[-1]
                result.pop()
                a=result[-1]
                result.pop()
                result.append(int(ops[tokens[i]](int(a), int(b))))


        return result[-1]