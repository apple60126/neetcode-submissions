# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0 
        
        left = self.height(root.left)
        right = self.height(root.right)
        candidate1 = left + right
        candidate2 = max(self.diameterOfBinaryTree(root.left), self.diameterOfBinaryTree(root.right))

        return max(candidate1, candidate2)
        

    def height(self, node):
        if not node:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))


        