class Solution:
    def validPalindrome(self, s: str) -> bool:
        # Base case already a pallindrome
        if s == s[::-1]:
            return True
        
        # If not already then check
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                skipL = s[left+1 : right + 1]
                skipR = s[left:right]
                return skipL == skipL[::-1] or skipR == skipR[::-1]
            left += 1
            right -=1
        return True

        # Time complexity - O(n)
        # Space complexity - O(n) because we create two separate arrays 
        # for comparison