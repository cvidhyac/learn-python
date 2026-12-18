class Solution:

    def factorial(self, n: int) -> int:
        if n <= 1:
            return 1
        return self.factorial(n-1) * n

s = Solution()
print(s.factorial(5))
print(s.factorial(4))