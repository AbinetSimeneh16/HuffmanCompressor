from compressor import compress_file

# Create the sample text file required by test_compressor.py
with open("sample.txt", "wb") as file:
    file.write(b"This is a Huffman compression test.")

# Create the input files used by the test suite
test_files = {
    "empty.txt": b"",
    "single.txt": b"A" * 1000,
    "banana.txt": b"BANANA",
    "binary.txt": bytes(range(256)),
    "abcd.txt": b"ABCD",
    "repeated.txt": b"BANANA" * 1000,
}

for filename, data in test_files.items():
    with open(filename, "wb") as file:
        file.write(data)

# Create an archive with an invalid signature
with open("bad_signature.huf", "wb") as file:
    file.write(b"BAD!\n")

# Create an archive with a missing frequency-table entry
with open("missing_entry.huf", "wb") as file:
    file.write(b"HUF1\n3\n65 3\n66 1\n")

# Create a valid BANANA archive, then truncate its payload
compress_file("banana.txt", "banana_temp.huf")

with open("banana_temp.huf", "rb") as file:
    archive = file.read()

with open("truncated.huf", "wb") as file:
    file.write(archive[:-1])

print("All test files generated successfully!")