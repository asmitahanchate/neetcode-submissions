# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # Best way is to use DFS

        def dfs(node):
            # Base case
            if not node:
                return None
            # Base case success
            node.left, node.right = node.right, node.left
            dfs(node.left)
            dfs(node.right)
            return node
        return dfs(root)

        # Time complexity - O(n)
        # Space complexity - O(1)
