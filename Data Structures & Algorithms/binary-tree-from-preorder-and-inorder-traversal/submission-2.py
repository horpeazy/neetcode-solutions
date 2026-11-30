# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_map = {val: i for i, val in enumerate(inorder)}
        pre_iter = iter(preorder)

        def helper(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None
            val = next(pre_iter)
            node = TreeNode(val)
            m = inorder_map[val]
            node.left = helper(left, m - 1)
            node.right = helper(m + 1, right)
            return node

        return helper(0, len(inorder) - 1)