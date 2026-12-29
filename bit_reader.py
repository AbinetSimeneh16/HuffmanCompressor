class BitReader:

    def __init__(self, file):
        self.file = file
        self.current_byte = 0
        self.bit_count = 0

    def read_bit(self):

        if self.bit_count == 0:
            data = self.file.read(1)

            if not data:
                return None

            self.current_byte = data[0]
            self.bit_count = 8

        bit = (self.current_byte >> 7) & 1

        self.current_byte = (self.current_byte << 1) & 255
        self.bit_count -= 1

        return bit