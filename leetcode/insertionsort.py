from typing import List

class Solution:
    def solve(self, arr: List[int]) -> List[int]:

        for i in range(1, len(arr)):
            j = i - 1
            while j >= 0 and arr[j + 1] < arr[j]:
                temp = arr[j + 1]
                arr[j + 1] = arr[j]
                arr[j] = temp
                j -= 1
        return arr

s = Solution()
print(s.solve([4, 5, 3, 6, 2 ,1]))


