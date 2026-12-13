class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # # range(2...9) instead of 1...n
        # # Created a map to traverse depending on the digit
        # digToAlpha = {"2":"abc", "3":"def", "4":"ghi",
        #        "5":"jkl", "6":"mno", "7":"pqrs",
        #        "8":"tuv", "9":"wxyz"}
        # result = []
        # combinations = ""
        
        # def dfs(i, combinations):
        #     # Base case
        #     if len(combinations) == len(digits):
        #         result.append(combinations)
        #         return
        #     for c in digToAlpha[digits[i]]:
        #         dfs(i+1, combinations+c)

        # if digits:
        #     dfs(0, combinations)
        # return result
        # # Worst case time complecity - O(n.4^n)
        # # 9 has 4 chars what if we get 9999 so 4 and then each of the 4 chars
        # # map to 4 more and so on so worst case goes up to 4^n
        # # we do this for n chars so O(n.4^n)

        digiToAlpha = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8":"tuv", "9": "wxyz"}
        # 0 and 1 not included
        # Combinations problem. Return ALL possible letter combinations that digits
        # can represent

        result = []
        if not digits:
            return []
        def backtrack(path):
            # Anything about duplicates? No
            #Base case 
            if len(path) == len(digits):
                result.append("".join(path))
                return

            for dig in digiToAlpha[digits[len(path)]]:
                # Make a choice
                
                path.append(dig)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
                