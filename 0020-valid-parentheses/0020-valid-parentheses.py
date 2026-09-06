class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}  
        stack = []
        for c in s:
            if c in pairs:
                if not stack: #stack empty
                    return False
                elif stack[-1]!=pairs[c]: # its not the same opener
                    return False
                else: 
                    stack.pop()
            else:
                stack.append(c)
        return not stack


        