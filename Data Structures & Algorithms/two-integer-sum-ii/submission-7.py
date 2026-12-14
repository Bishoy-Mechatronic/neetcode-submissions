class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res = []
        rP = len(numbers)-1
        lP = 0
        flag = True
        while(flag):
            summation = numbers[rP]+numbers[lP]
            if summation>target:
                rP -=1
            elif summation<target:
                lP +=1
            else:
                flag = False
                res.append(lP+1)
                res.append(rP+1)

        return res
        