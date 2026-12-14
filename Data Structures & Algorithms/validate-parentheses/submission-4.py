class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        flag = False
        if len(s)%2 > 0:
            return False
        for char in s:
            if char == '(' or char == '{' or char == '[':
                stack.append(char)
            elif char == ')' and len(stack) > 0:
                flag = stack.pop() == '('
                if flag == False:
                    return flag
            elif char == '}' and len(stack) > 0:
                flag = stack.pop() == '{'
                if flag == False:
                    return flag                
            elif char == ']' and len(stack) > 0:
                flag = stack.pop() == '['
                if flag == False:
                    return flag
        if len(stack) > 0:
            flag = False
        return flag