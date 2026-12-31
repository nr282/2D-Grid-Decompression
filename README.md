# 2D Grid Decompression

# Setup

One of the major data structures in Computer Science is a 2D array. 2D arrays often represent a continuous domain, where an element $(i,j)$ of the array is an average or aggregation of a corresponding domain element $I(i,j)$.

$I(i,j)$ can be thought of as a grid cell. 

The function of moving from the continuous domain to the aggregated domain can be thought of as a compression. 

# Decompression

An inverse of this compression is required. 

This repository provides provides the minimal energy decompression of the 2D array into a function representing the continuous domain.

# How To Use 

There are two solvers (1) Laplace Equation Solver and (2) Variational Solver. 

##### The Variational Solver can be called via: create_two_dimensional_function.

##### An example of the a call can be found in variational_solver/tests/tests.py 
##### There is a function in test_create_two_dimensional_function_with_random_data.










