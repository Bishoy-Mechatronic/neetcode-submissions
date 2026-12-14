class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        rI = len(numbers)-1
        lI = 0 
        is_last_gt = False
        is_new_left = True
        valid_pair_reached = False
        while(True):
            summation = numbers[lI]+numbers[rI]
            if summation == target:
                valid_pair_reached = True
                break
            if is_new_left:
                if summation > target:
                    rI -= 1
                    is_new_left = False
                else:
                    if rI >= len(numbers) - 1:
                        lI += 1
                        is_new_left = True
                    else: 
                        rI += 1
                        is_new_left = False
                is_last_gt = summation > target
            else:
                if summation < target and is_last_gt or summation > target and not is_last_gt:
                    lI += 1
                    is_new_left = True
                    is_last_gt = False
                rI = rI + (1 if summation < target else -1)
                is_last_gt = summation > target
            
        return [lI+1, rI+1]