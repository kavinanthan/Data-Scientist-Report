# Day04
import numpy as np

def p1(values):
    return np.array(values)

def p2(arr):
    return arr.shape

def p3(arr):
    return arr.ndim

def p4(arr):
    return arr.size

def p5(arr, index):
    return arr[index]

def p6(arr, start, stop):
    return arr[start:stop]

def p7(arr):
    return np.sum(arr)

def p8(arr):
    return np.mean(arr)

def p9(arr):
    return np.max(arr), np.min(arr)

def p10(rows):
    return np.array(rows)

def p11(arr, row, col):
    return arr[row, col]

def p12(arr, row):
    return arr[row]

def p13(arr, col):
    return arr[:, col]

def p14(arr):
    return np.sum(arr, axis=1)

def p15(arr):
    return np.sum(arr, axis=0)

def p16(arr):
    return arr.T

def p17(arr, rows, cols):
    return arr.reshape(rows, cols)

def p18(blocks):
    return np.array(blocks)

def p19(arr, block, row, col):
    return arr[block, row, col]

def p20(arr, axis):
    return np.sum(arr, axis=axis)
