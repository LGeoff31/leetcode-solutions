class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        return sorted([key for key, freq in Counter(bulbs).items() if freq%2==1])