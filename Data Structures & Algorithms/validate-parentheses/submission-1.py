class Solution:
    def isValid(self, s: str) -> bool:
        hpp = { ')': '(', ']':'[', '}':'{'}
        stack = []

        for x in s:
            if x not in hpp:
                stack.append(x)
            else:
                if not stack:
                    return False
                else:
                    popped = stack.pop()
                    if popped != hpp[x]:
                        return False
        return not stack


        