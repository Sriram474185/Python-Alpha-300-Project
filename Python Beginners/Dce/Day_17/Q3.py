def bst_to_circular_dll(root: TreeNode) -> TreeNode:
    if not root:
        return None

    first = None
    last = None

    def inorder(node: TreeNode):
        nonlocal first, last
        if not node:
            return

        inorder(node.left)

        if last:
            last.right = node
            node.left = last
        else:
            
            first = node
        last = node

        inorder(node.right)

    inorder(root)

    first.left = last
    last.right = first

    return first
