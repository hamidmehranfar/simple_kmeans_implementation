import clustering_module as cm
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np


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


def customers_clustering():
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
    showGraph(values, clusters, label)