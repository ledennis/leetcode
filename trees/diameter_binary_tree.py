# Given the root of a binary tree, return the length of the diameter of the tree.
#
# The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.
#
# The length of a path between two nodes is represented by the number of edges between them.
#
# Thoughts
# The diameter will always go through the root, meaning that the longest path should be the max depth between two nodes added together from the root.
# To traverse this, the max length needs to be returned when traveling between two children. This can be done recursively.
# Time O(n) since each node is counted once
# I was wrong, originally I thought the node would always be in the path of the longest path but that can be not true. This means that the longest path
# for each node needs to be calculated and bubble up to determine the highest.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def diameter_binary_tree(root: TreeNode):
    best = [0]
    if not root:
        return 0
    height(root, best)
    return best[0]

def height(parent: TreeNode, best):
    if not parent:
        return 0
    left = height(parent.left, best)
    right = height(parent.right, best)
    best[0] = max(best[0], left+right)
    return 1 + max(left, right)

a = TreeNode(1)
b = TreeNode(2)
c = TreeNode(3)
d = TreeNode(4)
e = TreeNode(5)

a.left = b
b.left = d
b.right = e
a.right = c

print(diameter_binary_tree(a))