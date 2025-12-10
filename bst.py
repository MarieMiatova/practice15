class TreeNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1                


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def _height(self, node):
        return node.height if node else 0

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def insert(self, key, value):
        self.root = self._insert(self.root, key, value)

    def _insert(self, node, key, value):
        if node is None:
            return TreeNode(key, value)

        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value          

        self._update_height(node)
        return node

    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return node.value
            elif key < node.key:
                node = node.left
            else:
                node = node.right
        return None

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            min_node = node.right
            while min_node.left:
                min_node = min_node.left
            node.key = min_node.key
            node.value = min_node.value
            node.right = self._delete(node.right, min_node.key)

        if node:
            self._update_height(node)
        return node

    def height(self):
        return self._height(self.root)

    def is_balanced(self):
        return self._check_balanced(self.root)

    def _check_balanced(self, node):
        if node is None:
            return True

        left_h = self._height(node.left)
        right_h = self._height(node.right)

        if abs(left_h - right_h) > 1:
            return False

        return self._check_balanced(node.left) and self._check_balanced(node.right)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append((node.key, node.value))
            self._inorder(node.right, result)