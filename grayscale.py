import numpy
def grayscale(img):
    height, width, channels = img.shape
    for y in range((height)):
        for x in range((width)):
            gray = 0
            c = 0
            while (c < 3) and (c < channels):
                gray += img[y][x][c].astype(numpy.uint32)
                c += 1
            gray /= 3
            c = 0
            while (c < 3) and (c < channels):
                img[y][x][c] = gray.astype(img.dtype)
                c += 1

    return img
                