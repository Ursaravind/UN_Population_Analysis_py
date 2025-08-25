import matplotlib.pyplot as plt


def plot(x_bar, y_bar, x_label, y_label, title, xticks=0, path=""):
    plt.figure(figsize=(10, 6))
    plt.bar(list(x_bar), y_bar)
    plt.title(title, fontweight="bold")
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    if xticks != 0:
        plt.xticks(xticks, rotation=90)
    plt.xticks(rotation=90)
    plt.savefig(path)
    plt.tight_layout()
    plt.show()
