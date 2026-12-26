class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        result = []
        count_dict = Counter(bulbs)
        for bulb, count in count_dict.items():
            if count % 2 == 1:
                result.append(bulb)
        result.sort()
        return result