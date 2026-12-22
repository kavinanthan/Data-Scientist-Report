# Day04
import numpy as np

def create_1d_array(values):
    return np.array(values)

def array_shape(arr):
    return arr.shape

def array_ndim(arr):
    return arr.ndim

def array_size(arr):
    return arr.size

def access_1d_element(arr, index):
    return arr[index]

def slice_1d_array(arr, start, stop):
    return arr[start:stop]

def sum_1d_array(arr):
    return np.sum(arr)

def mean_1d_array(arr):
    return np.mean(arr)

def max_min_1d_array(arr):
    return np.max(arr), np.min(arr)

def create_2d_array(rows):
    return np.array(rows)

def access_2d_element(arr, row, col):
    return arr[row, col]

def get_row(arr, row):
    return arr[row]

def get_column(arr, col):
    return arr[:, col]

def row_sums(arr):
    return np.sum(arr, axis=1)

def column_sums(arr):
    return np.sum(arr, axis=0)

def transpose_2d(arr):
    return arr.T

def reshape_array(arr, rows, cols):
    return arr.reshape(rows, cols)

def create_3d_array(blocks):
    return np.array(blocks)

def access_3d_element(arr, block, row, col):
    return arr[block, row, col]

def sum_3d_axis(arr, axis):
    return np.sum(arr, axis=axis)
