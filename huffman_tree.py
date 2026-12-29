
import heapq
from huffman_node import HuffmanNode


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
