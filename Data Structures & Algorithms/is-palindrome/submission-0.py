class Solution:
    def isPalindrome(self, s: str) -> bool:
        modified_s = "".join(s.split())
        # s[start:end:step] 
        # Below means start at the end, continue till the beginning and in reverse
        # .join() takes in a list 
        # List comprehension to clean the string and make sure it is lowercase 
        # List comprehension for making sure the string is alphanumeric
        cleaned_string = "".join(ch.lower() for ch in modified_s if ch.isalnum())
        return cleaned_string == cleaned_string[::-1]