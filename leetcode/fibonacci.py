class Fibonacci:
    def solve(self, n):
        if n <= 1:
            return 1
        return self.solve(n-1) + self.solve(n-2)

s = Fibonacci()
print(s.solve(4))