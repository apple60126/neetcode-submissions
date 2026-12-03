# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        if root is None:
            return 0
        l_height = self.maxDepth(root.left)
        r_height = self.maxDepth(root.right)
        throughRoot = l_height + r_height
        subTrees = max(self.diameterOfBinaryTree(root.right), self.diameterOfBinaryTree(root.left))

        return max(throughRoot, subTrees)
    
    def maxDepth(self, root):
        if root is None:
            return 0
        
        return 1 + max(self.maxDepth(root.right), self.maxDepth(root.left))
        

