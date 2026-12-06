class Solution:
    def trap(self, height: List[int]) -> int:

        if not height:
            return 0 
        
        res = 0
        l, r = 0, len(height) - 1

        leftMax,rightMax = height[l], height[r]

        while l < r:
            if leftMax < rightMax:
                l +=1 
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]
            else:
                r -=1
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]
        return res




# brute force solution will be indexing one by one, checking if theres elevation between each of the two indexes, use min and then add to res 
# time: O(n^2)
# space: O(n) possibly, for storing



# must be a way to calculate area in between containers as well as make sure the bins height is subtracted in the area
# two pointers for moving through the bins

# 


