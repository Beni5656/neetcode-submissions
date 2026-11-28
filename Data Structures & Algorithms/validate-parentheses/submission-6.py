class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ')': '(',
            '}':'{',
            ']':'[',
        }
        stack = []

        for i in range(len(s)):
            if (s[i] in ('(', '{', '[')):
                stack.append(s[i])
            elif (not stack or pairs[s[i]] != stack[-1]):
                return False
            else:
                stack.pop()
        
        return not stack