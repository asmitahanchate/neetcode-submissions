class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Brute force approach 
        result = []

        for i in range(len(arr)):
            if i == len(arr) -1:
                result.append(-1) # Last element case
            else:
                result.append(max(arr[i+1:]))
        return result


            
        