from bst import BinarySearchTree as T

t = T()
for i in [8, 3, 10, 1, 6, 9, 14, 4, 7]: t.insert(i, i*i)

print("Дерево:", [k for k,_ in t.inorder()])
print("Высота:", t.height(), "| Сбалансировано:", t.is_balanced())
print("search(6) →", t.search(6))
t.delete(3)
print("После delete(3):", [k for k,_ in t.inorder()], "| Высота:", t.height())