import os

from huffman_tree import count_frequencies, build_huffman_tree, generate_codes
from bit_writer import BitWriter


def write_header(file, frequencies):
    file.write(b"HUF1\n")

    file.write(str(len(frequencies)).encode("ascii") + b"\n")

    for byteval in sorted(frequencies):
        frequency = frequencies[byteval]

        line = f"{byteval} {frequency}\n"
        file.write(line.encode("ascii"))


def compress_file(input_path, output_path):

    with open(input_path, "rb") as file:
        data = file.read()

    original_size = len(data)

    frequencies = count_frequencies(data)
    root = build_huffman_tree(frequencies)
    codes = generate_codes(root)

    with open(output_path, "wb") as output_file:
        write_header(output_file, frequencies)

        if len(frequencies) > 1:
            writer = BitWriter(output_file)

            for byteval in data:
                code = codes[byteval]

                for bit in code:
                    writer.write_bit(int(bit))

            writer.finish()

    archive_size = os.path.getsize(output_path)

    print("Compression successful!")
    print(f"Original size: {original_size} bytes")
    print(f"Archive size: {archive_size} bytes")

    if original_size == 0:
        print("Percentage saved: N/A (empty file)")
    else:
        percentage_saved = (
            1 - archive_size / original_size
        ) * 100

        print(f"Percentage saved: {percentage_saved:.2f}%")
