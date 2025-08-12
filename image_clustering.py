import handwriting_clustering as hc
import numpy as np
import cv2
from PIL import Image
import random


def readImage(values, path):
    img = cv2.imread(path)
    matrix = img[:, :, 0]

    d = 16

    for i in range(0, 34):
        for j in range(0, 33):
            if i > 11 and j == 32:
                continue
            y = matrix[i * d:(i + 1) * d, j * d: (j + 1) * d]
            z = y.reshape(d * d)
            values.append(z)


def showImage(picture, name):
    b = np.zeros((16, 16), dtype=np.uint8)
    for num in range(len(picture)):
        i = int(num / 16)
        j = num % 16
        b[i][j] = picture[num]

    img = Image.fromarray(b)
    img.save(name + ".png")
    # img.show()


def handwriting_clustering():
    values = []
    readImage(values, "USPS_1_5\\usps_1.jpg")
    readImage(values, "USPS_1_5\\usps_2.jpg")
    readImage(values, "USPS_1_5\\usps_3.jpg")
    readImage(values, "USPS_1_5\\usps_4.jpg")
    readImage(values, "USPS_1_5\\usps_5.jpg")
    random.shuffle(values)
    cluster = hc.Cluster(size=256, min_value=0, max_value=255)
    for k in range(5, 6, 1):
        count = 1
        labels, clusters = cluster.k_mean(values, k)

        for c in clusters:
            showImage(c, "cluster " + str(count))
            count += 1

        counter = np.zeros(shape=k)
        count = 1

        for i in range(len(values)):
            check = True
            for j in range(k):
                if counter[j] < 5:
                    check = False
                    break
            if check is True:
                break

            if counter[labels[i]] < 5:
                showImage(values[i], "c " + str(labels[i]) + " " + str(count))
                count += 1
                counter[labels[i]] += 1
