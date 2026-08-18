class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered_str = "".join(char.lower() for char in s if char.isalnum())
        rev_str = filtered_str[::-1]
        if rev_str == filtered_str:
            return True
        return False