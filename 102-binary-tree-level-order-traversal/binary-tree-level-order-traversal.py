# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        queue=deque()
        res=[]
        queue.append(root)
        while len(queue)!=0:
            size=len(queue)
            level=[]
            for i in range(size):
                e=queue.popleft()
                level.append(e.val)
                if e.left is not None:
                    queue.append(e.left)
                if e.right is not None:
                    queue.append(e.right)
            res.append(level)
        return res 
        