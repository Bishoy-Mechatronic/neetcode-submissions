class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        unique = set()
        for i, num in enumerate(nums):
            target = -num
            subList = nums[:i] + nums[i+1:]
            twoSumOutput = self.twoSum(subList,target)
            for eachOut in twoSumOutput:
                if len(eachOut)>0:
                    eachOut.append(num)
                    eachOut.sort()
                    unique.add(tuple(eachOut))            
        return list(unique)
    
    def twoSum(self, nums: List[int], target: int) -> List[List[int]]:
        seen = {}
        res = []
        out = []
        for i, num in enumerate(nums):
            remaining = target - num

            if remaining in seen:
                res = [remaining, num]
                out.append(res)

            seen[num] = i
        return out