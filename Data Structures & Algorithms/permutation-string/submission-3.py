class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        chars1 = [0] * 26
        chars2 = [0] * 26

        # Build two freq arrays, first window of s2 of size len(s1)
        for i in range(len(s1)):
            chars1[ord(s1[i]) - ord("a")] += 1
            chars2[ord(s2[i]) - ord("a")] += 1
        
        # Count how many positions match between the two arrays 
        matches = 0
        for i in range(26):
            matches += (1 if chars1[i] == chars2[i] else 0)

        # Slide window from left to right across s2
        l = 0
        for r in range(len(s1), len(s2)):
            # If at any point there are 26 matches
            if matches == 26:
                return True

            # Add new right chars and remove left cars
            index = ord(s2[r]) - ord("a")
            chars2[index] += 1
            if chars1[index] == chars2[index]:
                matches += 1
            elif chars1[index] + 1 == chars2[index]:
                matches -= 1

            index = ord(s2[l]) - ord("a")
            chars2[index] -= 1
            if chars1[index] == chars2[index]:
                matches += 1
            elif chars1[index] - 1 == chars2[index]:
                matches -= 1
            l += 1

        return matches == 26