class BitWriter:

    def __init__(self, file):
        self.file = file
        self.current_byte = 0
        self.bit_count = 0

    def write_bit(self, bit):

        self.current_byte = (self.current_byte << 1) | bit
        self.bit_count += 1

        if self.bit_count == 8:
            self.file.write(bytes([self.current_byte]))
            self.current_byte = 0
            self.bit_count = 0

    def finish(self):

        if self.bit_count > 0:
            self.current_byte <<= (8 - self.bit_count)
            self.file.write(bytes([self.current_byte]))

            self.current_byte = 0
            self.bit_count = 0