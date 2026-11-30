# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:

        def hasPathSumTracked(root: Optional[TreeNode], targetSum: int, path: List[int]):
            if not root:
                return False

            path.append(root.val)

            if not root.left and not root.right:
                if sum(path) == targetSum:
                    return True

            if root.left and hasPathSumTracked(root.left, targetSum, path):
                return True

            if root.right and hasPathSumTracked(root.right, targetSum, path):
                return True

            path.pop()

            return False
        
        res = hasPathSumTracked(root, targetSum, [])

        return res
        