# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        arr = []

        def createSmallestArr(root):
            if not root.right and not root.left:
                arr.append(root.val)
                return

            if root.left:
                createSmallestArr(root.left)
            arr.append(root.val)

            if root.right:
                createSmallestArr(root.right)

            return

        createSmallestArr(root)

        return arr[k - 1]




        

        