# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []



        def fn(head):
            nonlocal res

            if head is None:
                return 


            fn(head.left)

            if len(res) == k:
                return

            res.append(head.val)
            fn(head.right)

        fn(root)
        return res[k-1]
        