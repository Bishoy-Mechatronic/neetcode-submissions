class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            if nums[i] > 0:
                return res
            if i > 0 and nums[i] - nums[i-1] == 0:
                continue
            leftP = i+1
            rightP = len(nums) - 1
            while leftP < rightP:
                sumOfTriplet = nums[i] + nums[leftP] + nums[rightP]
                if sumOfTriplet == 0:            
                    res.append([nums[i],nums[leftP],nums[rightP]])
                    rightP -=1
                    leftP +=1
                    while leftP < rightP and nums[leftP]-nums[leftP-1] == 0:
                        leftP +=1
                    while leftP < rightP and nums[rightP]-nums[rightP+1] == 0:
                        rightP -=1
                elif sumOfTriplet > 0:
                    rightP -=1
                elif sumOfTriplet < 0:
                    leftP +=1
        return res