class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Add negatives of all stones
        stones = [-s for s in stones]
        # Heap
        heapq.heapify(stones)
        # Same as other solution but everything is negative
        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)
            if second > first:
                heapq.heappush(stones, first - second)

        stones.append(0)
        return abs(stones[0])