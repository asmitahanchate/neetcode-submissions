class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        # We could have compared indeices but there's duplicates 
        # Or actually if you see them then continue
        # Very comlicated
        # result = []
        # freq = {num:idx+1 for idx,num in enumerate(set(nums))}
        # print(freq)
        # for i in nums:
        #     if i in result:
        #         continue
        #     print(freq)
        #     if i in freq and freq[i] != i:
        #         result.append(freq[i])
        # print(result)

        compare = [i for i in range(1,len(nums)+1)]
        result = []
        print(compare)
        for i in compare:
            if i not in nums:
                result.append(i)
        return result