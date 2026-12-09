class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0

        

        # Traverse histogram from left to right
        for i, h in enumerate(heights):
            start = i
            
            
            # Go through stack until we reach a height lower than current height
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                # Area at current height and max width
                area = height * (i - index)
                maxArea = max(maxArea, area)
                # update starting index of new shorter bar, as far left as possible
                start = index
            stack.append((start, h))

        # Process remaining bars in the stack
        for i, h in stack:
            # n - total number of bars
            n = len(heights)
            maxArea = max(maxArea, h * (n - i))
        return maxArea