# Example 1:

# Input: s = "()"

# Output: true

# Example 2:

# Input: s = "()[]{}"

# Output: true

# Example 3:

# Input: s = "(]"

# Output: false

# Example 4:

# Input: s = "([])"

# Output: true

# Example 5:

# Input: s = "([)]"

# Output: false

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for i in s:
            if i == '(' or i == '{' or i == '[':
                stack.append(i)

            elif i == ')':
                if not stack or stack[-1] != '(':
                    return False
                stack.pop()

            elif i == '}':
                if not stack or stack[-1] != '{':
                    return False
                stack.pop()

            elif i == ']':
                if not stack or stack[-1] != '[':
                    return False
                stack.pop()

        return len(stack) == 0


obj = Solution()
print(obj.isValid("()"))
