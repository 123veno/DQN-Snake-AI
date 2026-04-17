import matplotlib.pyplot as plt

import numpy as np

import matplotlib
matplotlib.use('TkAgg')

def plot(scores, mean_scores):
    plt.clf()
    plt.title('Training Performance')
    plt.xlabel('Number of Games')
    plt.ylabel('Score')
    plt.plot(scores)
    plt.plot(mean_scores)
    plt.legend(['Score', 'Mean Score'])
    plt.pause(0.1)

    plt.savefig("training_graph.png")   # ✅ ADD THIS

    # Original plots
    plt.plot(scores, label='Score')
    plt.plot(mean_scores, label='Mean Score')

    # 🔥 Smoothed curve (ADD HERE)
    if len(scores) > 20:
        window = 20
        smooth_scores = np.convolve(scores, np.ones(window)/window, mode='valid')
        plt.plot(smooth_scores, label='Smoothed Score')

    # Highlight best score
    max_score = max(scores)
    max_index = scores.index(max_score)
    plt.scatter(max_index, max_score)
    plt.text(max_index, max_score, f'Max: {max_score}')

    plt.legend()
    plt.pause(0.1)