class Solution:
    def climbStairs(self, n: int) -> int:
        # At each step, we only need to know the number
        # of steps it took to reach the last 2 steps
        # We know the first and second step are gonna have 
        # only 1 permutation each
        uno, dos = 1, 1
        # Fibonacci 
        for i in range(n-1):
            temp = uno
            uno = uno + dos
            dos = temp
        return uno