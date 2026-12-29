from huffman_tree import count_frequencies

data = b"BANANA"

f = count_frequencies(data)

print(f)

for byte_value in sorted(f):
    print(
        "Byte:", byte_value,
        "Frequency:", f[byte_value]
    )
binary_data = bytes([0, 10, 65, 255, 0, 10])

print(count_frequencies(binary_data))