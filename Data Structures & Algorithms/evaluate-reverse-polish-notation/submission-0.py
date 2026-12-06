class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            if c == "+":
                stack.append(stack.pop() + stack.pop())
            elif c== "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif c== "*":
                stack.append(stack.pop() * stack.pop())
            elif c == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(float(b)/ a))
            else:
                stack.append(int(c))
        return stack[0]
       


            
           




# brute force solution, go through the loop and each time there is a operator value append the two values between together run the proper loop

#
# if + in tokens: every n value before (check until theres another operator) gets added
# if - in tokens: every n value gets substracke
# this is O(n^2)

# time complexity: O(n)
# space complexity: O(n)