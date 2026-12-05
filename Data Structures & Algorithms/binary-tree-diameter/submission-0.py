# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Basically levels - 1? Also anything from root is the longest
        # DFS more of a medium problem
        # Declare a global variable
        self.result = 0 # Declared with self. so that it is accessible inside the dfs func

        # We have to essentially return height of left + height of right for every node
        # Whichever node has the max of height(left) + height(right) that's the ans
        # This returns the height
        def dfs(curr):
            if not curr:
                return 0 
            left = dfs(curr.left)
            right = dfs(curr.right)
            self.result = max(self.result, left + right)
            return 1 + max(left, right) # Takes in the height

        dfs(root)
        return self.result