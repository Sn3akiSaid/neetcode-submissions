class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = {}
        # Count chars in s1
        for c in s1:
            # get(key, value) - value is an optional return value if key doesn't exist 
            count1[c] = 1 + count1.get(c,0)
            
        need = len(count1)
            
        # Starting point i
        for i in range(len(s2)):
            # Build frequency map for every starting point in s2
            count2, cur = {}, 0

            # Go from i to end of s2
            for j in range(i, len(s2)):
                # Build freq map, 1+count2.get changes val
                count2[s2[j]] = 1 + count2.get(s2[j], 0)
                # Break out of loop if we exceed window,
                # so if the freq of a char in s1 exceeds number of same char in s2
                if count1.get(s2[j], 0) < count2[s2[j]]:
                    break
                # If the count matches for that character
                if count1.get(s2[j], 0) == count2[s2[j]]:
                    # Increase cur num of matches
                    cur += 1
                # cur num of matches in this window == num of keys in count1
                if cur == need:
                    return True
        return False