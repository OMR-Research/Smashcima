import unittest

import cv2
import numpy as np

from smashcima.assets.glyphs.mung.extraction.get_line_endpoints import \
    get_line_endpoints


class GetLineEndpointsTest(unittest.TestCase):
    def test_it_finds_both_ends_of_a_line(self):
        # cv2.findNonZero returns (N, 1, 2) in OpenCV 4 and (N, 2) in OpenCV 5
        mask = np.zeros((60, 20), dtype=np.uint8)
        cv2.line(mask, (10, 5), (10, 55), color=1, thickness=3)

        points = sorted(get_line_endpoints(mask), key=lambda p: p.y)

        self.assertEqual(len(points), 2)
        self.assertAlmostEqual(points[0].y, 5, delta=3)
        self.assertAlmostEqual(points[1].y, 55, delta=3)

    def test_it_returns_nothing_for_an_empty_mask(self):
        mask = np.zeros((20, 20), dtype=np.uint8)
        self.assertEqual(get_line_endpoints(mask), [])
