# Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.
#
# According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both p and q as descendants (where we allow a node to be a descendant of itself).”
#
# Example 1:
#
# Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
# Output: 3
# Explanation: The LCA of nodes 5 and 1 is 3.
# Example 2:
#
#
# Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
# Output: 5
# Explanation: The LCA of nodes 5 and 4 is 5, since a node can be a descendant of itself according to the LCA definition.
# Example 3:
#
# Input: root = [1,2], p = 1, q = 2
# Output: 1
#
#
# Constraints:
#
# The number of nodes in the tree is in the range [2, 105].
# -109 <= Node.val <= 109
# All Node.val are unique.
# p != q
# p and q will exist in the tree.

# Thoughts
# I want to figure out the base cases.
# 1. If you are the ancestor, and p and q can be found on both left and right edges, you are the LCA
# 2. You are P, Q is found either left or right of P, this means that if you are P, you should always return P since Q hasn't been found yet
# 3. Same rule as 2 but applied to Q
# So, always return P or Q if found or return T (ancestor) that has P and Q on L and R edges
# Not sure how to optimize right now, since best case is O(n)
# Since I've already scanned the entire tree recursively, the base cases will always return the correct answer, so no multiple
# searches should be done. To combine this altogether, I can return left or right, which will always return the non None answer

class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None
def lca_bst(root: TreeNode, p: TreeNode, q: TreeNode):
    return lca_bst_helper(root, p, q)

def lca_bst_helper(curr: TreeNode, p: TreeNode, q: TreeNode):
    if not curr:
        return None
    if curr.val == p.val or curr.val == q.val:
        return curr
    else:
        left = lca_bst_helper(curr.left, p, q)
        right = lca_bst_helper(curr.right, p, q)
        if left and right:
            return curr
        return left or right

a = TreeNode(0)
b = TreeNode(1)
c = TreeNode(2)
d = TreeNode(3)
e = TreeNode(4)
f = TreeNode(5)
g = TreeNode(6)
h = TreeNode(7)
i = TreeNode(8)

d.left = f
d.right = b
b.left = a
b.right = i
f.left = g
f.right = c
c.left = h
c.right = e

print(lca_bst(d, f, e).val)