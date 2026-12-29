from compressor import compress_file


with open("empty.txt", "wb") as file:
    pass

compress_file("empty.txt", "empty.huf")


with open("single.txt", "wb") as file:
    file.write(b"A" * 10)

compress_file("single.txt", "single.huf")


for filename in ["empty.huf", "single.huf"]:
    with open(filename, "rb") as file:
        archive = file.read()

    print(filename, ":", len(archive), "bytes")
    print(archive)