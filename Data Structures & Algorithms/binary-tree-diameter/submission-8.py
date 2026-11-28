# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    maxDiameter = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.countDepth(root)
        return self.maxDiameter

    def countDepth(self, root) -> int:
        if (root == None):
            return 0
        
        leftCount = self.countDepth(root.left)
        rightCount = self.countDepth(root.right)

        self.maxDiameter = max(self.maxDiameter, leftCount + rightCount)

        return max(leftCount, rightCount) + 1
        