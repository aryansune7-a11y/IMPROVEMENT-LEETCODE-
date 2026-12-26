class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        new = []

        for i in range(len(bulbs)):
            if bulbs[i] not in new:
                new.append(bulbs[i])

            else:
                new.remove(bulbs[i])

        return sorted(new)