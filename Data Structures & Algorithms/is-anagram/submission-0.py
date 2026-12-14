class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        isAnagram = False
        s_sorted = "".join(sorted(s))
        t_sorted = "".join(sorted(t))
        if s_sorted == t_sorted:
            isAnagram = True
        return isAnagram
