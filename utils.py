from matplotlib.axes import Axes


def hide_spines(ax: Axes, dimensions: list[str]):
    expected = {"bottom", "top", "left", "right"}
    outliers = set(dimensions) - expected
    if outliers:
        raise ValueError(f"Invalid input: {outliers}")
    for d in dimensions:
        ax.spines[d].set_visible(False)
