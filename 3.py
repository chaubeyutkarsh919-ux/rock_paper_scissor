import numpy as np


def matmul_forward(x: np.ndarray,
                   w: np.ndarray) -> np.ndarray:
# //
# compute the forward pass of a matrix multiplication 
# //

assert x.shape[1] == w.shape[0],\
#     for matrix multiplication , the number of columns in the first array should match
# the number of rows in the second ; instead the number of columns in the 
# first array is  and the number of rows in the second array is 
format(x.shape[1], w.shape[0])

#matrix multiplication
N = np.dot(x, W)

return N