class Solution:
    def isValid(self, s: str) -> bool:
        i = 0
        stack = []

        while i < len(s):
            print(s[i])
            if (s[i] == '(' or s[i] == '{' or s[i] == '['):
                stack.append(s[i])
                i += 1
            elif (s[i] == ')' and len(stack) > 0 and stack.pop() == '('):
                i += 1
                continue
            elif (s[i] == '}' and len(stack) > 0 and stack.pop() == '{'):
                i += 1
                continue
            elif (s[i] == ']' and len(stack) > 0 and stack.pop() == '['):
                i += 1
                continue
            else:
                return False

            print(stack)
        

        if len(stack) != 0:
            return False

        return True