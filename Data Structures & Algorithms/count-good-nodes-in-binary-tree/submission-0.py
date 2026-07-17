# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(root, max_value):
            if not root:
                return 0
            count = 0
            if int(root.val) >= max_value:
                count+=1
            new_max = max(max_value, root.val)
            
            return count + dfs(root.left, new_max) + dfs(root.right, new_max)
        return dfs(root, root.val)