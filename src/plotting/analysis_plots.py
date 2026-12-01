"""
File provides analysis plots for the 2D Variational Framework.


"""

import numpy as np
import matplotlib.pyplot as plt

def load_data():

    expanded = np.loadtxt("../random_data_image_expanded.txt")
    original = np.loadtxt("../random_data_image_original.txt")


    val1 = expanded[1, :]
    val2 = expanded[2, :]
    val3 = expanded[3, :]
    val4 = expanded[4, :]
    plt.plot(val1)
    plt.plot(val2)
    plt.plot(val3)
    plt.plot(val4)
    plt.savefig("../random_data_image_original.png")

    plt.show()

    plt.clf()

    val1 = expanded[:,8]
    val2 = expanded[:,9]
    val3 = expanded[:,10]
    val4 = expanded[:,11]
    val5 = expanded[:, 12]
    val6 = expanded[:, 13]
    val7 = expanded[:, 14]
    plt.plot(val1)
    plt.plot(val2)
    plt.plot(val3)
    plt.plot(val4)
    plt.plot(val5)
    plt.plot(val6)
    plt.plot(val7)
    plt.savefig("../random_data_image_expanded.png")

    return expanded, original


if __name__ == "__main__":

    load_data()