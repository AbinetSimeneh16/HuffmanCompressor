
class HuffmanNode:

    def __init__(self, byteval, f, left=None, right=None):
        self.byteval = byteval
        self.f = f

        self.left = left
        self.right = right

        if byteval is not None:
            self.smallbyte = byteval
        else:
            self.smallbyte = min(
                left.smallbyte,
                right.smallbyte
            )

    def is_leaf(self):
        return self.left is None and self.right is None
