# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
        
        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        # Exactly the value we want to delete. Now check how many children
        else:
            if not root.left:
                return root.right 
            elif not root.right:
                return root.left
            # Two children 
            else:
                cur = root.right
                while cur.left:
                    cur = cur.left  # Keep going left in the right subtree to find min
                root.val = cur.val # Replace the value at root with this value
                root.right = self.deleteNode(root.right, root.val) # Call this recursively on that node

        return root



        