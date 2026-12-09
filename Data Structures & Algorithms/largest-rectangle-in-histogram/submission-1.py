class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index
            stack.append((start, h))
        
        for i, h in stack:
            maxArea=  max(maxArea, h * (len(heights) - i))
        return maxArea


        


                
            
            
        
        

    




    
            




# area = width * height
# 
# why cant we do a two pointer loop along with stack to check?

# how can we implement stack? maybe append each area to stack




# brute force solution would be to go through the index of the array and check if the area is the largest for given n size.