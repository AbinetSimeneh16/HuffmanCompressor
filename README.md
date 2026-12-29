# Huffman File Compressor

A lossless file compression and decompression program implemented in Python using the Huffman coding algorithm.

The program compresses files by assigning shorter binary codes to frequently occurring bytes and longer binary codes to less frequent bytes. It can then reconstruct the original file from the compressed archive without losing any data.

This project implements the Huffman coding algorithm, binary file handling, bit-level encoding and decoding, and a custom archive format.
## Features

- **Lossless compression:** Reconstructs the original file without losing data.
- **Huffman coding:** Builds a binary Huffman tree based on byte frequencies.
- **Frequency analysis:** Counts the occurrences of all possible byte values (0–255).
- **Priority queue:** Uses a min-heap to efficiently build the Huffman tree.
- **Bit-level encoding:** Packs Huffman codes into bytes.
- **Bit-level decoding:** Reads individual bits to reconstruct the original data.
- **Custom archive format:** Stores the frequency table and compressed binary payload.
- **Command-line interface:** Supports both file compression and decompression.
- **Error handling:** Detects invalid archive signatures, missing frequency entries, and incomplete compressed data.
- **Special-case handling:** Supports empty files and files containing only one distinct byte.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AbinetSimeneh16/HuffmanCompressor.git
```

### 2. Navigate to the project directory

```bash
cd HuffmanCompressor
```

### 3. Run the program

The project uses Python 3 and does not require external dependencies.

To see the available commands:

```bash
py main.py --help
```
## Usage

The program provides two main operations: compression and decompression.

### Compress a file

```bash
py main.py compress input.txt output.huf
```

- `input.txt`: The original file to compress.
- `output.huf`: The compressed archive that will be created.

Example:

```bash
py main.py compress banana.txt banana.huf
```

### Decompress a file

```bash
py main.py decompress input.huf restored.txt
```

- `input.huf`: The compressed archive.
- `restored.txt`: The file that will be reconstructed.

Example:

```bash
py main.py decompress banana.huf restored.txt
```

The decompressed file should be identical to the original file.

### Command-line help

To see the available commands and their arguments:

```bash
py main.py --help
```
## Archive Format

The program uses a custom binary archive format identified by the signature `HUF1`.

Each archive consists of two main parts:

1. **Header:** Contains the file signature, the number of distinct byte values, and their frequencies.
2. **Compressed payload:** Contains the Huffman-encoded data packed into bytes.

### Header structure

```text
HUF1
3
65 3
66 1
78 2
```

For example, this header represents the contents of `BANANA`:

| Byte value | Frequency |
|---|---:|
| 65 (A) | 3 |
| 66 (B) | 1 |
| 78 (N) | 2 |

The frequency table is stored in ascending order of byte values.

### Special cases

- **Empty file:** Contains a header with zero distinct byte values and no payload.
- **Single-byte file:** Stores the byte value and its frequency without requiring a compressed payload.

The decompressor reconstructs the Huffman tree from the frequency table, then decodes the payload to recover the original data.
## Testing

The project includes tests for the main components and important edge cases.

The implementation has been tested with:

- **Empty files:** Verifies compression and decompression of files containing no data.
- **Single-byte files:** Tests files containing only one distinct byte.
- **BANANA:** Checks frequency counting, Huffman tree construction, encoding, and decoding.
- **Equal-frequency bytes:** Tests deterministic Huffman tree construction and bit encoding.
- **Binary data:** Tests all 256 possible byte values.
- **Repeated data:** Tests compression of highly repetitive input.
- **Corrupted archives:** Checks error handling for invalid signatures, missing frequency entries, and truncated payloads.
- **Round-trip testing:** Verifies that decompressed files are identical to their original files.

To run an individual test, use:

```bash
py test_decompressor.py
```

Other test files can be executed in the same way, for example:

```bash
py test_tree.py
py test_compressor.py
py test_special_cases.py
```
## Project Structure

HuffmanCompressor/
|
|-- bit_reader.py
|-- bit_writer.py
|-- compressor.py
|-- huffman_node.py
|-- huffman_tree.py
|-- main.py
|
|-- test_node.py
|-- test_frequency.py
|-- test_tree.py
|-- test_codes.py
|-- test_bit_writer.py
|-- test_bit_reader.py
|-- test_header.py
|-- test_compressor.py
|-- test_special_cases.py
|-- test_decompressor.py

### Main modules

- `huffman_node.py`: Defines the Huffman tree node.
- `huffman_tree.py`: Handles frequency counting, tree construction, code generation, header parsing, and decompression.
- `bit_writer.py`: Packs individual bits into bytes.
- `bit_reader.py`: Reads individual bits from compressed data.
- `compressor.py`: Handles file compression and archive creation.
- `main.py`: Provides the command-line interface.

## License

This project was developed for educational purposes as an implementation of the Huffman coding algorithm.