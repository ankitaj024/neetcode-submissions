# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, max_so_far):
            if not root:
                return 0

            is_good = 1 if root.val >= max_so_far else 0

            new_max = max(max_so_far , root.val)

            left_good = dfs(root.left, new_max)
            right_good = dfs(root.right, new_max)

            return is_good + left_good + right_good
        return dfs(root, root.val)