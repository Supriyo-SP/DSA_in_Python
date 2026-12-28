# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def goodNodes(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        if not root:
            return 0

        def countGood(node,maxVal):
            if not node:
                return 0
            count = 1 if node.val>=maxVal else 0
            new = max(maxVal, node.val)
            count += countGood(node.left,new)
            count += countGood(node.right,new)
            return count
        return countGood(root,root.val)


if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(1, TreeNode(3))
    root.right = TreeNode(4, TreeNode(1), TreeNode(5))
    print(Solution().goodNodes(root))
        