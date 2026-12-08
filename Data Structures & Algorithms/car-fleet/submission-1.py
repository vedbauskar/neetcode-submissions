class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:



        cars = []
        stack = []

        for i in range(len(position)):
            cars.append((position[i], speed[i]))
            
        cars.sort(reverse=True)
        
        for i, n in cars:
            hours = (target - i) / n
            if not stack or hours > stack[-1]:
                stack.append(hours)
        
        return len(stack)


# brute force solution:
# have to calculate for each index in the array if the position at end matches (if speed is different)

# i think we can implement a stack in the sense that its added if the speed + position = end position
# does not need to be implemented in the stack if its lower, can be appended to new stack

# hmm
