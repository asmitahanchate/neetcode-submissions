# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Do an inOrder traveral and add to an array
        # return (k-1)th element of the list?
        result = []

        def inOrder(node):
            if not node:
                return
            inOrder(node.left)
            result.append(node.val)
            inOrder(node.right)
        inOrder(root)
    
        return result[k-1]