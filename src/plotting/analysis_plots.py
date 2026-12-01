"""
File provides analysis plots for the 2D Variational Framework.


"""

import numpy as np
import matplotlib.pyplot as plt

def load_data():

    expanded = np.loadtxt("../random_data_image_expanded.txt")
    original = np.loadtxt("../random_data_image_original.txt")


    val1 = expanded[8, :]
    val2 = expanded[9, :]
    val3 = expanded[10, :]
    val4 = expanded[11, :]
    plt.plot(val1)
    plt.plot(val2)
    plt.plot(val3)
    plt.plot(val4)

    plt.show()

    plt.clf()

    val1 = expanded[:,8]
    val2 = expanded[:,9]
    val3 = expanded[:,10]
    val4 = expanded[:,11]
    plt.plot(val1)
    plt.plot(val2)
    plt.plot(val3)
    plt.plot(val4)
    plt.show()

    return expanded, original


if __name__ == "__main__":

    load_data()