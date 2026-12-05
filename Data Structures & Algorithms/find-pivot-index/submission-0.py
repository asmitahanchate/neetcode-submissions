class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix = []
        postfix = []
        pre,post = 0,0

        for n in nums:
            pre += n
            prefix.append(pre)
        for n in nums[::-1]:
            post +=n 
            postfix.append(post)
        postfix = postfix[::-1]

        for idx in range(len(prefix)):
            if prefix[idx] == postfix[idx]:
                return idx
        return - 1