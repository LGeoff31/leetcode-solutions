class Solution:
    def bulbSwitch(self, n: int) -> int:
        perfect_square_count = 0

        i = 1
        while i**2 <= n:
            perfect_square_count += 1
            i += 1

        return perfect_square_count
