from huffman_tree import count_frequencies, build_huffman_tree


data = b"BANANA"

frequencies = count_frequencies(data)

root = build_huffman_tree(frequencies)


def print_tree(node, level=0):

    if node is None:
        return

    print("  " * level, end="")

    if node.is_leaf():
        print(f"Byte: {node.byteval}, Frequency: {node.f}")
    else:
        print(f"Internal node, Frequency: {node.f}")

    print_tree(node.left, level + 1)
    print_tree(node.right, level + 1)


print_tree(root)