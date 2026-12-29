
import heapq
from huffman_node import HuffmanNode
from bit_reader import BitReader

def count_frequencies(data):

    f = {}

    for byte in data:
        if byte in f:
            f[byte] += 1
        else:
            f[byte] = 1

    return f


def build_huffman_tree(f):

    if not f:
        return None

    heap = []

    for byteval, frequency in f.items():

        node = HuffmanNode(byteval, frequency)

        heapq.heappush(
            heap,
            (node.f, node.smallbyte, node)
        )

    while len(heap) > 1:

        first = heapq.heappop(heap)[2]
        second = heapq.heappop(heap)[2]

        parent = HuffmanNode(
            None,
            first.f + second.f,
            first,
            second
        )

        heapq.heappush(
            heap,
            (parent.f, parent.smallbyte, parent)
        )

    return heapq.heappop(heap)[2]

def generate_codes(root):

    codes = {}

    def traverse(node, code):

        if node is None:
            return

        if node.is_leaf():
            codes[node.byteval] = code
            return

        traverse(node.left, code + "0")
        traverse(node.right, code + "1")

    if root is not None:
        traverse(root, "")

    return codes

# Decompressor
def read_header(file):

    signature = file.readline()

    if signature != b"HUF1\n":
        raise ValueError("Invalid file signature")

    line = file.readline()

    if not line:
        raise ValueError("Missing distinct byte count")

    try:
        distinct_count = int(line.decode("ascii").strip())
    except (ValueError, UnicodeDecodeError):
        raise ValueError("Invalid distinct byte count")

    if distinct_count < 0 or distinct_count > 256:
        raise ValueError("Invalid distinct byte count")

    frequencies = {}

    for i in range(distinct_count):

        line = file.readline()

        if not line:
            raise ValueError("Missing frequency table entry")

        try:
            byteval, frequency = map(
                int,
                line.decode("ascii").split()
            )
        except (ValueError, UnicodeDecodeError):
            raise ValueError("Invalid frequency table entry")

        if byteval < 0 or byteval > 255 or frequency <= 0:
            raise ValueError("Invalid frequency table entry")

        if byteval in frequencies:
            raise ValueError("Duplicate byte in frequency table")

        frequencies[byteval] = frequency

    if list(frequencies) != sorted(frequencies):
        raise ValueError("Frequency table is not sorted")

    return frequencies
def decode_data(file, root, frequencies):

    total_bytes = sum(frequencies.values())
    decoded = bytearray()

    if root is None:
        return decoded

    if root.is_leaf():
        return bytes([root.byteval]) * total_bytes

    reader = BitReader(file)
    current = root

    while len(decoded) < total_bytes:

        bit = reader.read_bit()

        if bit is None:
            raise ValueError("Compressed payload ended prematurely")

        if bit == 0:
            current = current.left
        else:
            current = current.right

        if current.is_leaf():
            decoded.append(current.byteval)
            current = root

    return decoded
def decompress_file(input_path, output_path):

    with open(input_path, "rb") as file:

        frequencies = read_header(file)

        root = build_huffman_tree(frequencies)

        decoded = decode_data(file, root, frequencies)

    with open(output_path, "wb") as file:
        file.write(decoded)

    print("Decompression successful!")
    print("Restored size:", len(decoded), "bytes")