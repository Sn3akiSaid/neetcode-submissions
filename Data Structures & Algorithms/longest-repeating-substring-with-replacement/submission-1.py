class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charSet = set(s)
        res = 0

        # Fix a target character c

        # How long can this window be if we want entire
        # window to become the character c using at most 
        # k replacements
        for c in charSet:
            # Count of chars c inside window
            count = l = 0
            # How many characters inside window already match c
            # Slide right pointer across string
            for r in range(len(s)):
                if s[r] == c:
                    count += 1
                # If num of chars that DONT match c is > k
                # i.e. window needs more than k replacements
                while (r - l + 1) - count > k:
                    # Shrink from left
                    if s[l]== c:
                        count -= 1
                    # move left pointer
                    l += 1

                res = max(res, r - l + 1)
        return res