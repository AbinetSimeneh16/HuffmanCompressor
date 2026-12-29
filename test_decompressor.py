from huffman_tree import read_header
from compressor import compress_file
from huffman_tree import build_huffman_tree, generate_codes,count_frequencies
from huffman_tree import read_header, decode_data
from huffman_tree import decompress_file

compress_file("sample.txt", "sample.huf")

with open("sample.huf", "rb") as file:
    frequencies = read_header(file)
    root = build_huffman_tree(frequencies)
    codes = generate_codes(root)


    print("Recovered frequencies:", frequencies)
    print("Reconstructed Huffman codes:", codes)
    print("Next position:", file.tell())
with open("sample.huf", "rb") as file:

    frequencies = read_header(file)
    root = build_huffman_tree(frequencies)

    decoded = decode_data(file, root, frequencies)

    print("Decoded data:", decoded)
    print("Decoded text:", decoded.decode("ascii"))
decompress_file("sample.huf", "restored.txt")

with open("restored.txt", "rb") as file:
    restored = file.read()

print("Restored content:", restored)

test_cases = [
    ("empty.txt", b""),
    ("single.txt", b"A" * 1000),
    ("banana.txt", b"BANANA"),
    ("binary.txt", bytes(range(256)))
]

for input_name, original_data in test_cases:

    with open(input_name, "wb") as file:
        file.write(original_data)

    archive_name = input_name + ".huf"
    restored_name = input_name + ".restored"

    compress_file(input_name, archive_name)
    decompress_file(archive_name, restored_name)

    with open(restored_name, "rb") as file:
        restored_data = file.read()

    print("Test:", input_name)
    print("Original size:", len(original_data))
    print("Restored size:", len(restored_data))
    print("Identical:", original_data == restored_data)
    print("-----------------------------")
data = b"ABCD"

frequencies = count_frequencies(data)
root = build_huffman_tree(frequencies)
codes = generate_codes(root)

print("Frequencies:", frequencies)
print("Huffman codes:", codes)