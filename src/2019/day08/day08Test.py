import unittest
import itertools

import day08

INPUT_FILE = 'input.txt'


class MyTestCase(unittest.TestCase):

    def test_something1(self):

        filename = INPUT_FILE

        lines = []

        with open(filename) as fp:
            for cnt, line in enumerate(fp):
                line = line.strip()
                lines.append(line)

        print(len(lines), len(lines[0]))

        w = 25
        h = 6

        all_pixels = list(map(lambda p: int(p), (lines[0])))
        print(all_pixels)
        print(len(all_pixels), all_pixels[0], all_pixels[1])

        def chunks(lst, n):
            """Yield successive n-sized chunks from lst."""
            for i in range(0, len(lst), n):
                yield lst[i:i + n]

        chunked = list(chunks(all_pixels, w * h))

        zero_counts = list(map(lambda layer: len(list(filter(lambda p: p == 0, layer))), chunked))

        min_zeros = min(zero_counts)

        min_zero_index = zero_counts.index(min_zeros)

        layer_min_zeros = chunked[min_zero_index]

        one_count_on_layer = len(list(filter(lambda p: p == 1, layer_min_zeros)))
        two_count_on_layer = len(list(filter(lambda p: p == 2, layer_min_zeros)))

        checksum = one_count_on_layer*two_count_on_layer

        self.assertEqual(2806, checksum)

        pixels = []
        for p in range(0, w*h):
            pixel = 2
            for layer in chunked:
                layer_pixel = layer[p]
                if layer_pixel != 2:
                    pixel = layer_pixel
                    break
            pixels.append(pixel)

        print(pixels)

        output = ""
        for p in range(0, w*h):
                if p % w == 0:
                    output += "\n"
                pixel = pixels[p]
                if pixel == 0:
                    output = output + " "
                if pixel == 1:
                    output = output + "#"
                if pixel == 2:
                    output = output + "."

        print(output)


if __name__ == '__main__':
    unittest.main()
