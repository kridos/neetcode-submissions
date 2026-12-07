class Solution:
    def isValid(self, s: str) -> bool:
        map = {
            "(": ")",
            "{": "}",
            "[": "]"
            }

        stack = []

        for ch in s:
            if ch in map.keys():
                stack.append(ch)
            else:
                if not stack or map[stack[-1]] != ch:
                    return False
                else:
                    stack.pop()

        return not stack
        