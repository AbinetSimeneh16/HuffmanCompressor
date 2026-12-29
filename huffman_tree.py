
def count_frequencies(data):

    f = {}

    for byte in data:
        if byte in f:
            f[byte] += 1
        else:
            f[byte] = 1

    return f
