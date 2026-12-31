# 2D Grid Decompression

# Setup

One of the major data structures in Computer Science is a 2D array. A 2D array can be represented by arr[i,j].

2D arrays often represent a continuous domain, where an element $arr[i,j]$ of the array is an average or aggregation of a corresponding continuous domain element:

$$I(i,j) = x \in \[i * h,(i+1) * h\], y \in \[j * h,(j+1) * h\]$$

$I(i,j)$ can be thought of as a grid cell of a 2D Euclidean Domain. 

$$arr(i,j) = \int_{i * h}^{(i+1) * h} \int_{j * h}^{(j+1) * h} u(x,y) dxdy$$

The function of moving from the continuous domain to the aggregated domain can be thought of as a compression. 

# Decompression

An inverse of this compression is required. 

This repository provides provides the minimal energy decompression of the 2D array into a function representing the continuous domain.

# How To Use 

There are two solvers (1) Laplace Equation Solver and (2) Variational Solver. The major files are: 
- Variational Solver: src/variational_solver/variational_solver.py
- Laplace Solver: src/laplace_solver/laplace_solver.py

# Authors

Nathaniel Rogalskyj has a Bachelors degree in Computer Science and Mathematics from Cornell. He has previously worked in research roles at Amazon Web Services and SIG. 










