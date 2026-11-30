# Given the root of a binary tree, return its maximum depth.
#
# A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.
#
# Example 1:
#
#
# Input: root = [3,9,20,null,null,15,7]
# Output: 3
# Example 2:
#
# Input: root = [1,null,2]
# Output: 2
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [0, 104].
# -100 <= Node.val <= 100
#
# Thoughts
# I've already done this doing the diameter of the binary tree where I used the assumption that the longest path contained the node
# The longest path would be the addition of both left and right from the root of the max depth of each, but we need to keep count of nodes rather than edges
# Time O(n)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def max_depth_binary_tree(root: TreeNode | None):
    if not root:
        return 0
    return max(max_depth_binary_tree_helper(root.left, 1), max_depth_binary_tree_helper(root.right, 1))

def max_depth_binary_tree_helper(node: TreeNode | None, count: int):
    if not node:
        return count
    return max(max_depth_binary_tree_helper(node.left, count+1), max_depth_binary_tree_helper(node.right, count+1))