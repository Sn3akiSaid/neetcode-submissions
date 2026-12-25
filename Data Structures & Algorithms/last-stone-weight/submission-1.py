class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) > 1:
            x = stones.pop(stones.index(max(stones)))
            y = stones.pop(stones.index(max(stones)))
            if y < x:
                stones.append(x - y)

        if stones:
            return stones[0]
        return 0