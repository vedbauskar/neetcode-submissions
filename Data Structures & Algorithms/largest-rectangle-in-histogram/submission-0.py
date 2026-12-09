class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        best = 0
        n = len(heights)

        for i in range(n + 1):
            if i == n:
                current = 0
            else:
                current = heights[i]
            while stack and heights[stack[-1]] > current:
                top = stack.pop()
                height = heights[top]
                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i 
                area = height * width
                if area > best:
                    best = area
            stack.append(i)
        return best


                
            
            
        
        

    




    
            




# area = width * height
# 
# why cant we do a two pointer loop along with stack to check?

# how can we implement stack? maybe append each area to stack




# brute force solution would be to go through the index of the array and check if the area is the largest for given n size.