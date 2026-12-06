class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        closetoOpen = {"}" : "{", "]" : "[", ")" : "("}

        for c in s:
            if c in closetoOpen:
                if stack and stack[-1] == closetoOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False

# this will be O(n) time and space complexity: only goes through iteration once and uses hashset to chekc

# brute force would be to constantly remove the validate the closest brackets then remove them
# for example we would iterate through the loop and the closest one '[]', '{}', or '()' would get removed, then iterate again again 
# would be O(n^2) time complexity and O(n) space