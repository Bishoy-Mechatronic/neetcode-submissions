class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = True
        cleaned_text = "".join(char for char in s if char.isalnum()).lower()
        reversed_text = cleaned_text[::-1]
        charcounts = len(cleaned_text)
        for i in range(charcounts):
            if cleaned_text[i] != reversed_text[i]:
                res = False
        return res
