class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_ints = {}
        output_list = []       
        
        seen = {}

        for i, num in enumerate(nums):
            remaining = target - num

            if remaining in seen:
                return [seen[remaining], i]

            seen[num] = i
        return seen