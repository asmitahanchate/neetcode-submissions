class Solution:
    def isPalindrome(self, s: str) -> bool:
        # cleaned_string = "".join(s.split())
        # cleaned_string = [cg.lower() for cg in cleaned_string if cg.isalnum()]
        # return cleaned_string == cleaned_string[::-1]

        # time complexity - O(n)
        # cleaned_string = "".join(s.split()) 
        # cleaned_string = [char.lower() for char in cleaned_string if char.isalnum()]
        # return cleaned_string == cleaned_string[::-1]
        cleaned_string = "".join(s.split()) 
        cleaned_string = [char.lower() for char in cleaned_string if char.isalnum()]
        left, right = 0, len(cleaned_string) - 1
        while left < right:
            if cleaned_string[left] != cleaned_string[right]:
                return False
            left += 1
            right -=1
        return True