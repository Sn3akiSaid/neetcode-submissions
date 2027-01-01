class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        countT, window = {}, {}

        # Go through the t chars and add them to hashmap, increasing count
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        # how many chars currently meet the required count and 
        # how many distinct chars we need to match
        have, need = 0, len(countT)
        # Store the best window
        res, resLen = [-1, 1], float("infinity")
        l = 0

        for r in range(len(s)):
            # current char
            c = s[r]
            # Go through window of that char, increasing count
            window[c] = 1 + window.get(c, 0)
            
            # the char is in the map of t chars,
            # and the count in the window matches the count in t hashmap
            if c in countT and window[c] == countT[c]:
                have += 1

            # Valid window
            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        return s[l : r + 1] if resLen != float("infinity") else ""
