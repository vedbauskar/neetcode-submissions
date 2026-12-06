class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                waitingDay = stack.pop()
                result[waitingDay] = i - waitingDay
            stack.append(i)
        return result


            




    # brute force solution:
    # n^2, were gonna check one by one iterate through entire loop and compare if the next index is the next large numbe
    # o(n^2) time, space o(n=)