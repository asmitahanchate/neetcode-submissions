class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:


        result = []
        def backtrack(path):
            result.append(path[:])
            
            for num in nums:
                # If vilotaes constraints
                if path and num <= path[-1]: #Basically to not add smaller numbers
                    continue
                # Make a choice 
                path.append(num)
                # Go deeper
                backtrack(path)
                # Undo
                path.pop()
        backtrack([])
        return result