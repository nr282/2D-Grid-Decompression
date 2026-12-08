from depixelation.dexpixelation import (depixelation_with_boundary_correction,
                                        depixelation_with_boundary_correction_random_data,
                                        test_depixelate_complete_image
                                        )
import unittest

class TestDepixelation(unittest.TestCase):

    @unittest.skip
    def test_pixelation_with_boundary(self):
        depixelation_with_boundary_correction()

    @unittest.skip
    def test_pixelation_without_boundary_and_random_data(self):

        depixelation_with_boundary_correction_random_data()

    def test_pixelation_on_real_image(self):
        """
        Tests the de-pixelation of an image.

        :return:
        """

        test_depixelate_complete_image()

if __name__ == '__main__':
    unittest.main()