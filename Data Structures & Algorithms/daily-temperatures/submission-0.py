class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        result = [0] * len(temperatures)
        stack = [] # A pair with temp and index
        # Need to go through results, of a stack of temperatures
        # the final result[i] will always be 0

        
        # Go through all temps in list
        for index, temp in enumerate(temperatures):
            # while stack is not empty and the current temperature 
            # is higher than the TOP of the stack
            while stack and temp > stack[-1][0]:
                # Pop the top element
                stackT, stackInd = stack.pop()
                # Compute how many days until the warmer day
                result[stackInd] = index - stackInd
            # Push current day into stack
            stack.append((temp, index))

        return result