# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # We have to get the heights of left and right subtree and check diff
        # Neetcode solution, return a bool value if balanaced or not
        # Along with the bool value also return the height of that subtree
        # Bottom up approach
        def dfs(curr):
            # An empty tree is also considered balanced so base case is
            if not curr:
                return [True,0]
            
            leftHeight = dfs(curr.left)
            rightHeight = dfs(curr.right)
            # Since height is on the second value we compare [1]
            # Also our boolean is on the first value i.e., [0] so we make sure that is also True for 
            # making sure tree is balanced
            diff = leftHeight[0] and rightHeight[0] and abs(leftHeight[1] - rightHeight[1]) <=1 
            #Return value is the bool for if the tree is balanced, height value
            return [diff, 1+ max(leftHeight[1],rightHeight[1])]
        # [0] has our boolen value that dfs returns    
        return dfs(root)[0]