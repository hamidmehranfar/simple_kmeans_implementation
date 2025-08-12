import random
import numpy as np


class Cluster:
    def __init__(self, size, min_value, max_value):
        self.size = size
        self.min_value = min_value
        self.max_value = max_value

    def random_cluster(self):
        c = np.zeros(shape=self.size)
        for i in range(self.size):
            c[i] = self.min_value[i] + (self.max_value[i] - self.min_value[i]) * random.random()
        return c

    def initializeClusters(self, k):
        clusters = []
        for i in range(k):
            clusters.append(self.random_cluster())
        return clusters

    def norm(self, vector):
        sum = 0
        for v in vector:
            sum += v ** 2
        return sum ** 0.5

    def getLabel(self, data, clusters):
        labels = []
        for vector in data:
            min_dist = float("inf")
            label = None

            for i in range(len(clusters)):
                new_dist = self.checkDistance(clusters[i], vector)
                if min_dist > new_dist:
                    min_dist = new_dist
                    label = i
            labels.append(label)
        return labels

    def vector_divide(self, v1, num):
        c = np.zeros(shape=self.size)
        for i in range(len(v1)):
            c[i] = v1[i] / num
        return c

    def updateCluster(self, data, labels, k):
        new_cluster = [np.zeros(self.size) for i in range(k)]
        counter = [0] * k

        for vector, label in zip(data, labels):
            new_cluster[label] = np.add(new_cluster[label], vector)
            counter[label] += 1

        for i in range(len(new_cluster)):
            if counter[i] != 0:
                new_cluster[i] = np.divide(new_cluster[i], counter[i])
        return new_cluster

    def checkDistance(self, v1, v2):
        c = np.zeros(shape=self.size)
        for i in range(len(v1)):
            c[i] = abs(v1[i] - v2[i])
        return self.norm(c)

    def stop(self, old_clusters, clusters, threshold=1e-2):
        move = 0
        for cl1, cl2 in zip(old_clusters, clusters):
            move += self.checkDistance(cl1, cl2)
        return move < threshold

    def k_mean(self, data, k):
        clusters = self.initializeClusters(k)
        counter = 0

        while True:
            old_clusters = clusters
            labels = self.getLabel(data, clusters)
            clusters = self.updateCluster(data, labels, k)
            counter += 1

            if self.stop(old_clusters, clusters):
                break

        return labels, clusters
