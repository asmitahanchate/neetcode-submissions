# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        level = 0
        if not root:
            return 0
        q = deque([root])
        while q:
            qLen = len(q)
            for i in range(qLen):
                node = q.popleft()
                if node:
                    q.append(node.left)
                    q.append(node.right)
            # Incremenet level after all nodes are processed in the for loop
            level += 1
        return level -1 
        # Time complexity - O(n) Best case - O(logn) for a balanced tree
        # Space compleity - O(h) where h is the height of the tree