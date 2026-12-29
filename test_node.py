from huffman_node import HuffmanNode

a = HuffmanNode(65, 3)
b = HuffmanNode(66, 2)

parent = HuffmanNode(None, 5, a, b)

print("Parent frequency:", parent.f)
print("Smallest byte:", parent.smallbyte)
print("Parent is leaf:", parent.is_leaf())
print("A is leaf:", a.is_leaf())