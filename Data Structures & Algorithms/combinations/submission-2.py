class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # result = []
        # combinations = []

        # def helper(i, result, combinations, n, k):
        #     # Base case 
        #     # We cannot have more than k values
        #     if len(combinations) == k:
        #         result.append(combinations.copy())
        #         return
        #     if i > n :
        #         return 
        #     # To include i (the value itself in range 1...n)
        #     combinations.append(i)
        #     helper(i+1, result, combinations, n, k)
        #     combinations.pop()
        #     helper(i+1, result, combinations, n, k)
        # helper(1, result, combinations, n, k)
        # return result

        result = []
        def backtrack(path):
            #Constraint is k so don't add yet
            if len(path) == k:
                result.append(path[:])
                return # Going deeper won't help
            # Choices 
            for num in range(1,n+1):
                if path and num <= path[-1]:
                    continue
                path.append(num)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
        