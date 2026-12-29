from huffman_tree import count_frequencies, build_huffman_tree, generate_codes

data = b"BANANA"

frequencies = count_frequencies(data)
root = build_huffman_tree(frequencies)

codes = generate_codes(root)

for byteval in sorted(codes):
    print("Byte:", byteval, "Code:", codes[byteval])