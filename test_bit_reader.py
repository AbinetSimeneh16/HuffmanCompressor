from bit_reader import BitReader

with open("test_output.bin", "wb") as file:
    file.write(bytes([0x9B, 0x00]))

with open("test_output.bin", "rb") as file:

    reader = BitReader(file)

    bits = ""

    for i in range(16):
        bit = reader.read_bit()
        bits += str(bit)

    print(bits)