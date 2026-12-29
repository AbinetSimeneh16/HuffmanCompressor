from compressor import write_header
from huffman_tree import count_frequencies

data = b"BANANA"
frequencies = count_frequencies(data)

with open("test_header.huf", "wb") as file:
    write_header(file, frequencies)

with open("test_header.huf", "rb") as file:
    result = file.read()

print(result.decode("ascii"))
print("Header size:", len(result), "bytes")