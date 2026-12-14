class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        isAnagram = False
        # First Sol
        # s_sorted = "".join(sorted(s))
        # t_sorted = "".join(sorted(t))
        # if s_sorted == t_sorted:
        #     isAnagram = True
        # Second Sol
        if s > t:
            long_string = s
            short_string = t
        else:
            long_string = t
            short_string = s            
        dict_chars = {}
        for char in long_string:
            if char in dict_chars:
                dict_chars[char] +=1
            else:
                dict_chars.update({char:1})
        for char in short_string:
            if char in dict_chars:
                dict_chars[char] -=1
        isAnagram = all(val == 0 for val in dict_chars.values())
        return isAnagram
