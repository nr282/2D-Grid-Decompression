from depixelation.dexpixelation import (depixelation_with_boundary_correction,
                                        depixelation_with_boundary_correction_random_data,
                                        depixelation_with_boundary_correction_random_data_multiple)
import unittest

class TestDepixelation(unittest.TestCase):

    @unittest.skip
    def test_pixelation_with_boundary(self):
        depixelation_with_boundary_correction()



    def test_pixelation_without_boundary_and_random_data(self):

        depixelation_with_boundary_correction_random_data()

    #def test_pixelation_without_boundary_and_random_data_multiple(self):
    #    depixelation_with_boundary_correction_random_data_multiple()

if __name__ == '__main__':
    unittest.main()