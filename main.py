import argparse

from compressor import compress_file
from huffman_tree import decompress_file


parser = argparse.ArgumentParser(
    description="Huffman File Compressor and Decompressor"
)

subparsers = parser.add_subparsers(
    dest="command",
    required=True
)

compress_parser = subparsers.add_parser(
    "compress",
    help="Compress a file"
)

compress_parser.add_argument("input")
compress_parser.add_argument("output")


decompress_parser = subparsers.add_parser(
    "decompress",
    help="Decompress a file"
)

decompress_parser.add_argument("input")
decompress_parser.add_argument("output")


args = parser.parse_args()


try:

    if args.command == "compress":
        compress_file(args.input, args.output)

    elif args.command == "decompress":
        decompress_file(args.input, args.output)

except FileNotFoundError as error:
    print(f"Error: File or directory not found: {error.filename}")

except OSError as error:
    print(f"Error: Could not read or write file: {error}")

except ValueError as error:
    print(f"Error: Invalid Huffman archive: {error}")
