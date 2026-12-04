class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] #store opener
        closer_label = {')': '(', ']':'[', '}': '{'}

        for c in s:
            if c in closer_label:
                if stack and stack[-1] == closer_label[c]:
                    stack.pop()
                else: return False
            else:
                stack.append(c)
        
        if stack :
            return False
        else:
            return True
        