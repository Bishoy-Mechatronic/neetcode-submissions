class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        unqiue_fruits = {}
        left_p = 0
        max_fruit = 0
        for right_p in range(len(fruits)):
            curr_fruit = fruits[right_p]
            unqiue_fruits[curr_fruit] = right_p
            if len(unqiue_fruits) > 2:
                oldest = min(unqiue_fruits, key=unqiue_fruits.get)
                left_p = unqiue_fruits.pop(oldest) + 1
            
            max_fruit = max(max_fruit, right_p - left_p + 1)
        return max_fruit




                