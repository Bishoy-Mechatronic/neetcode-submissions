class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = True
        cleaned_text = "".join(char for char in s if char.isalnum()).lower()
        charcounts = len(cleaned_text)
        last_index = len(cleaned_text)-1
        for i in range(0,last_index):
            if cleaned_text[i] != cleaned_text[last_index-i]:
                res = False
        return res
