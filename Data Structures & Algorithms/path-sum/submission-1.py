# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        result = []

        def dfs(node,currSum):
            if not node:
                return False 
            currSum += node.val
            if not node.left and not node.right: #We reached the leaf
                return currSum == targetSum  #Return true if this currSum was equal

            return dfs(node.left,currSum) or dfs(node.right,currSum)
        return dfs(root,0)
        
    # Time complexity - O(n)
    # If the tree is balanced then the time complexity is O(logn)
    # Space complexity - O(n) worst case for recusrion stack

        