class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = True
        cleaned_text = "".join(char for char in s if char.isalnum()).lower()
        reversed_text = cleaned_text[::-1]
        return cleaned_text == reversed_text

