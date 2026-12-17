# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        new_node=TreeNode(val)
        if root is None:
            return new_node
        node1=root 
        while True:
            if val>root.val:
                if root.right is not None:
                    root=root.right
                else:
                    root.right=new_node
                    break
            else:
                if root.left is not None:
                    root=root.left
                else:
                    root.left=new_node
                    break
        return node1



        