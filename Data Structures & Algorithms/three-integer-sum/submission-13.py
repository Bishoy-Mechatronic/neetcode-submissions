class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            leftP = i+1
            rightP = len(nums) - 1
            if nums[i] > 0:
                return res
            if i > 0 and nums[i] - nums[i-1] == 0:
                continue
            while leftP < rightP:
                sumOfTriplet = nums[i] + nums[leftP] + nums[rightP]
                if sumOfTriplet == 0:            
                    res.append([nums[i],nums[leftP],nums[rightP]])
                    rightP -=1
                    leftP +=1
                    while nums[leftP]-nums[leftP-1] == 0 and leftP < rightP:
                        leftP +=1
                    while nums[rightP]-nums[rightP+1] == 0 and leftP < rightP:
                        rightP -=1
                elif sumOfTriplet > 0:
                    rightP -=1
                    while nums[rightP]-nums[rightP+1] == 0 and leftP < rightP:
                        rightP -=1
                elif sumOfTriplet < 0:
                    leftP +=1
                    while nums[leftP]-nums[leftP-1] == 0 and leftP < rightP:
                        leftP +=1
        return res