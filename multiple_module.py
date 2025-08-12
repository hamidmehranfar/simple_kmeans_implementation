import numpy as np
import time

n = 100000000


def calculateGflop(exe_time):
    # 2n-1 operations (n Multiplication and n-1 Add) --> 2n
    flops = 2 * n
    Gflops = flops / (exe_time * (10**9))
    print("G flop/sec : " + str(Gflops))


def multiple(vector1, vector2):
    sum = 0
    for i in range(len(vector1)):
        sum = sum + (vector1[i] * vector2[i])
    return sum


def vectorMultiplication(vector1, vector2):
    start_time = time.time()
    answer = multiple(vector1, vector2)
    end_time = time.time()
    print("multiplication answer : " + str(answer))

    calculateGflop(end_time - start_time)


def test():
    v1 = np.random.rand(1, n)
    v2 = np.random.rand(1, n)
    vectorMultiplication(v1[0].T, v2[0])
