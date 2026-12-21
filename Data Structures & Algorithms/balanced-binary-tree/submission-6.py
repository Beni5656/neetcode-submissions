# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        result = self.getHeight(root)

        if result == -1:
            return False
        return True

    def getHeight(self, root) -> int:
        if root == None:
            return 0
        
        leftHeight = self.getHeight(root.left)
        if leftHeight == -1:
            return -1

        rightHeight = self.getHeight(root.right)
        if rightHeight == -1:
            return -1

        if abs(leftHeight - rightHeight) > 1:
            return -1
        
        return max(leftHeight, rightHeight) + 1
        
