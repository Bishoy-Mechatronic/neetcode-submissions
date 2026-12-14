class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        pointerL = 0
        pointerR = 1
        maxFruits = 0
        alreadyKnown = dict(zip(fruits[:2], [pointerL, pointerR]))
        if len(fruits) == 1:
            return 1
        if len(fruits) == 2:
            return 2
        for i in range(2,len(fruits)):
            pointerR = i
            if fruits[pointerR] in alreadyKnown or len(alreadyKnown) == 1:
                alreadyKnown.update({fruits[pointerR]:pointerR})
                if pointerR == len(fruits)-1:
                    maxFruits = max(maxFruits, pointerR - pointerL + 1)
            else:
                maxFruits = max(maxFruits,pointerR - pointerL)
                oldest_fruit = min(alreadyKnown, key=alreadyKnown.get)
                pointerL = alreadyKnown.get(oldest_fruit) + 1   
                del alreadyKnown[oldest_fruit]
                alreadyKnown.update({fruits[pointerR]:pointerR})
        return maxFruits