class Solution:
    def largestGoodInteger(self, num: str) -> str:
        # Freq method does not work because its a substring problem
        # The minute you see substring think of sliding window or two pointers
        # Think of this as k = 3
      
        best = ""
        for i in range(len(num) - 2):
            if num[i] == num[i+1] == num[i+2]:
                triple = num[i] * 3
                if triple > best:     # lex order works for digits
                    best = triple
        return best