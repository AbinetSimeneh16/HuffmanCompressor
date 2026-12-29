from bit_writer import BitWriter

test_cases = [
    ("10101010", "AA"),
    ("101", "A0"),
    ("111111111", "FF80")
]

for bits, expected in test_cases:

    with open("test_output.bin", "wb") as file:
        writer = BitWriter(file)

        for bit in bits:
            writer.write_bit(int(bit))

        writer.finish()

    with open("test_output.bin", "rb") as file:
        result = file.read().hex().upper()

    print("Input:", bits)
    print("Expected:", expected)
    print("Actual:", result)
    print("Passed:", result == expected)
    print()