# src/visualization.py

import matplotlib.pyplot as plt
import seaborn as sns


def bar_plot(x, y, title, figsize=(8,5)):
    plt.figure(figsize=figsize)
    sns.barplot(x=x, y=y)
    plt.title(title)
    plt.xticks(rotation=45)
    plt.show()


def line_plot(x, y, title, figsize=(10,5)):
    plt.figure(figsize=figsize)
    plt.plot(x, y)
    plt.title(title)
    plt.show()


def heatmap(data, title):
    plt.figure(figsize=(10,6))
    sns.heatmap(data, annot=True, cmap='coolwarm')
    plt.title(title)
    plt.show()


def save_plot(path):
    plt.savefig(path, bbox_inches='tight')
    plt.close()