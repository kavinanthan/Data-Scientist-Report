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

def p21(arr, value):
    return arr[arr > value]

def p22(arr, value):
    return np.where(arr > value, arr, 0)

def p23(arr):
    return np.sort(arr)

def p24(arr):
    return np.unique(arr)

def p25(arr):
    return arr.flatten()

def p26(a, b):
    return np.concatenate((a, b))

def p27(a, b):
    return np.vstack((a, b))

def p28(a, b):
    return np.dot(a, b)

def p29(arr):
    return np.cumsum(arr)

def p30(arr):
    return np.std(arr)

def p31(arr):
    return np.argmax(arr)

def p32(arr):
    return arr[0:2, 0:2]

def p33(arr):
    return np.diag(arr)

def p34(n):
    return np.eye(n)

def p35(rows, cols):
    return np.zeros((rows, cols))

def p36(rows, cols):
    return np.ones((rows, cols))

def p37(n, rows, cols):
    return np.arange(n).reshape(rows, cols)

def p38(arr):
    return arr[:, 0, :]

def p39(arr, axis):
    return np.mean(arr, axis=axis)

def p40(arr):
    return arr[arr % 2 == 0]
