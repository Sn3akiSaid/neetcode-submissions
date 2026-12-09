class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p, s) for p, s in zip(position, speed)]
        # Reverse sort based on position
        # Descending - Highest to lowest
        pair.sort(reverse=True)
        stack = []
        # A car cannot be passed, only caught up to

        # Catching up when reaching destination -> also a fleet

        # Fleet - cars driving at the same position and same speed

        # Need to look at the car position closest to target

        # How fast will that car reach target? If another car reaches
        # All cars start at 0, where will they all be after the 
        # time taken for the closest car to reach target has passed


        # And check if cars at further away positions can catch up
        # before or at the target destination
        
        for pos, speed in pair:
            time = (target - pos) / speed
            stack.append(time)

            # If there is more than 1 car in the stack
            # AND if the current (Top of stack) is a smaller time
            # than the time before, remove
            # Because we already sorted in descending time order
            # so subsequent times MUST be higher to catch up
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)



