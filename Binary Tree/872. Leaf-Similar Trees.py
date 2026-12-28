# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def leafSimilar(self, root1, root2):
        """
        :type root1: Optional[TreeNode]
        :type root2: Optional[TreeNode]
        :rtype: bool
        """
        def leafNode(node):
            leaves = []
            def dfs(root):
                if not root:
                    return
                if not root.left and not root.right:
                    leaves.append(root.val)
                    return
                dfs(root.left)
                dfs(root.right)
            dfs(node)
            return leaves
        return leafNode(root1) == leafNode(root2)   
        