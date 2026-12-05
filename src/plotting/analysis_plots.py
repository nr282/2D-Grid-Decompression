"""
File provides analysis plots for the 2D Variational Framework.


"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import LinearLocator

def plot_in_2D_original():

    fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
    Z = np.loadtxt("../random_data_image_original.txt")
    m,n=Z.shape

    # Make data.
    X = np.arange(0, m, 1)
    Y = np.arange(0, n, 1)
    X, Y = np.meshgrid(X, Y)
    # Plot the surface.
    surf = ax.plot_surface(X, Y, Z, cmap="coolwarm",
                           linewidth=0, antialiased=False)


    # Customize the z axis.
    ax.set_zlim(0, Z.max())
    ax.set_xlim(0, m)
    ax.set_ylim(0, n)
    ax.zaxis.set_major_locator(LinearLocator(10))
    # A StrMethodFormatter is used automatically
    ax.zaxis.set_major_formatter('{x:.02f}')

    # Add a color bar which maps values to colors.
    plt.title("Decompression of 2D Grid \n Application to Real Time Image Upscaling")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig("../random_data_image_complete_original.png")
    plt.show()

def plot_in_2D_expanded():

    fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
    Z = np.loadtxt("../random_data_image_expanded.txt")
    m,n=Z.shape

    # Make data.
    X = np.arange(0, m, 1)
    Y = np.arange(0, n, 1)
    X, Y = np.meshgrid(X, Y)
    # Plot the surface.
    surf = ax.plot_surface(X, Y, Z, cmap="coolwarm",
                           linewidth=0, antialiased=False)



    # Customize the z axis.
    ax.set_zlim(0, Z.max())
    ax.set_xlim(0, m)
    ax.set_ylim(0, n)
    ax.zaxis.set_major_locator(LinearLocator(10))
    # A StrMethodFormatter is used automatically
    ax.zaxis.set_major_formatter('{x:.02f}')

    # Add a color bar which maps values to colors.
    plt.title("Decompression of 2D Grid \n Application to Real Time Image Upscaling")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig("../random_data_image_complete_expanded.png")
    plt.show()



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
    plt.title("Validity Checks")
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

    #load_data()
    plot_in_2D_original()
    plot_in_2D_expanded()