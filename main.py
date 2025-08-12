import clustering_module as cm
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import multiple_module as mm


def findMinimum(vector, minimum):
    for i in range(len(vector)):
        if minimum[i] > vector[i]:
            minimum[i] = vector[i]


def findMaximum(vector, maximum):
    for i in range(len(vector)):
        if vector[i] > maximum[i]:
            maximum[i] = vector[i]


def checkMinimum(vector, min_values):
    for i in range(len(vector)):
        min_values[i] = vector[i]


def checkMaximum(vector, max_values):
    for i in range(len(vector)):
        max_values[i] = vector[i]


def showGraph(values, clusters, label):
    g = nx.Graph()
    color_map = []

    cluster_values = []
    counter = 0

    for i in range(len(clusters)):
        if i != len(clusters) - 1:
            g.add_edge(i, i + 1)
        cluster_values.append(counter)
        counter += 1
        color_map.append('green')

    counters = np.zeros(shape=5)

    for i in range(len(values)):
        check = True
        for j in range(5):
            if counters[j] < 5:
                check = False
                break
        if check:
            break

        if counters[label[i]] < 5:
            g.add_edge(counter, cluster_values[label[i]])
            color_map.append('blue')
            counters[label[i]] += 1
            counter += 1

    nx.draw_networkx(g, node_color=color_map)
    plt.show()


def sort(value, index):
    n = len(value)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if value[j] > value[j + 1]:
                value[j], value[j + 1] = value[j + 1], value[j]
                index[j], index[j + 1] = index[j + 1], index[j]
                swapped = True
        if not swapped:
            break


if __name__ == '__main__':
    myData = pd.read_csv("marketing_campaign_dataset.csv", encoding="latin-1", on_bad_lines="skip")
    vector_values = myData.drop(['Education', 'Marital_Status', 'Dt_Customer'], axis='columns')

    size = len(vector_values.Income)
    values = []

    min_value = np.zeros(shape=len(vector_values.values[0]))
    max_value = np.zeros(shape=len(vector_values.values[0]))

    minimum = [float('inf')] * len(vector_values.values[0])
    maximum = [float('-inf')] * len(vector_values.values[0])

    for i in range(0, size):
        values.append(vector_values.values[i])

        findMinimum(vector_values.values[i], minimum)
        findMaximum(vector_values.values[i], maximum)
        checkMinimum(minimum, min_value)
        checkMaximum(maximum, max_value)

    cluster = cm.Cluster(size=len(values[0]), min_value=min_value, max_value=max_value)
    label, clusters = cluster.k_mean(values, 5)

    distances = [None] * 5
    index = [None] * 5

    for i in range(len(label)):
        if distances[label[i]] is None:
            distances[label[i]] = []
            index[label[i]] = []
        distances[label[i]].append(cluster.checkDistance(clusters[label[i]], values[i]))
        index[label[i]].append(i)

    for i in range(len(clusters)):
        print("cluster " + str(i + 1) + " : " + str(clusters[i]) + "\nvalues : ")
        sort(distances[i], index[i])
        for j in range(5):
            if j < len(index[i]):
                print(values[index[i][j]])
            else:
                break
        print("--------------------------------------------")
