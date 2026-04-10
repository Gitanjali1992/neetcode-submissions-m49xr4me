class Solution:
    def isValid(self, s: str) -> bool:
        # s = "()"
        # s = "(("
        # s = "]]"
        # s = "({[]})"
        # s = "({])"
        # s = "(){}[]"
        # s = "(){}}{"
        # s = "(])"

        stack = []
        paranthesis_map = { ")" : "(", "]" : "[", "}" : "{" }

        for char in s:
            if char in paranthesis_map:
                if stack and stack[-1] == paranthesis_map[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        return True if not stack else False                   