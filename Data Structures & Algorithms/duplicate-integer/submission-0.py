class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        non_dublicate_set = set()
        duplicated = False
        for i in nums:
            if i in non_dublicate_set:
                duplicated = True
            else:    
                non_dublicate_set.add(i)
        return duplicated 

            