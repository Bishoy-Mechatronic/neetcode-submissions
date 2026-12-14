class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        freq = [[] for i in range(len(nums) + 1)]
        res = []
        for num in nums:
            counts[num] = counts.get(num,0) + 1
        for num, count in counts.items():
            freq[count].append(num)
        for l in freq[::-1]:
            for n in l:
                res.append(n)
                if len(res) == k:
                    return res