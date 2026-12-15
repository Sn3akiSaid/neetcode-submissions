class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # O(n) Time, O(n) Space - Due to O(n) look up times of set
        seen = set()
        for num in nums:
            if num in seen:
                return num
            seen.add(num)
        return -1 