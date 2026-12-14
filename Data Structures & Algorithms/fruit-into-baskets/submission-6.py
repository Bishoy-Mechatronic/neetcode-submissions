class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        last_seen = {}       
        left = 0
        best = 0
        for right, fruit in enumerate(fruits):
            last_seen[fruit] = right
            if len(last_seen) > 2:
                oldest = min(last_seen, key=last_seen.get)
                left = last_seen.pop(oldest) + 1
            best = max(best, right - left + 1)
        return best