# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (p == None and q != None) or (q == None and p != None):
            return False
        elif p == None and q == None:
            return True

        if p.val != q.val:
            return False
            
        leftValue = self.isSameTree(p.left, q.left)
        if leftValue == False:
            return False

        rightValue = self.isSameTree(p.right, q.right)
        if rightValue == False:
            return False
        
        return True