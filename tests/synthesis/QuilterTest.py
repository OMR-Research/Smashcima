import random
import unittest

import numpy as np

from smashcima.synthesis.page.Quilter import Quilter


def uneven_texture() -> np.ndarray:
    """Paper with fine grain whose left side is much darker than the right"""
    rng = np.random.default_rng(0)
    grain = rng.normal(0, 4, size=(300, 300, 1))
    shade = np.linspace(150, 220, 300)[None, :, None]
    bgr = np.clip(shade + grain, 0, 255).repeat(3, axis=2)
    alpha = np.full((300, 300, 1), 255)
    return np.concatenate([bgr, alpha], axis=2).astype(np.uint8)


class QuilterTest(unittest.TestCase):
    def quilt(self, seed: int) -> np.ndarray:
        return Quilter(random.Random(seed)).quilt_texture_to_dimensions(
            uneven_texture(), target_width_px=700, target_height_px=500
        )

    def test_the_given_rng_determines_the_result(self):
        np.random.seed(1)
        a = self.quilt(7)
        np.random.seed(2)
        b = self.quilt(7)
        self.assertTrue((a == b).all())

    def test_seam_costs_do_not_wrap_around(self):
        # a patch that is darker by one than the canvas is a near-perfect
        # match, so the seam must run through it and not through the part
        # that is brighter by 40
        canvas = np.full((20, 20, 3), 100, dtype=np.uint8)
        patch = np.full((20, 20, 3), 140, dtype=np.uint8)
        patch[:, 3] = 99
        quilter = Quilter(random.Random(0))
        result = quilter.overlap_canvas_over_patch(
            patch, overlap=8, canvas=np.hstack([canvas, canvas]), y=0, x=12
        )
        self.assertTrue((result[:, :3] == 100).all())
        self.assertTrue((result[:, 3] == 99).all())


if __name__ == "__main__":
    unittest.main()
