import matplotlib.pyplot as plt
import pandas as pd
from utils import hide_spines

df = pd.read_csv("./data/zomato-data.csv")


def preprocess_data():
    def handle_rate(raw_rate):
        if raw_rate is not None:
            value = str(raw_rate).split("/")
            return float(value[0])
        return None

    df["rate"] = df["rate"].map(handle_rate)


def show_restaurant_type_summary():
    restaurant_type_groups = df["listed_in(type)"].value_counts().reset_index()
    _, ax = plt.subplots(figsize=(6, 4))
    bars = ax.barh(
        restaurant_type_groups["listed_in(type)"],
        restaurant_type_groups["count"],
        edgecolor="none",
    )
    ax.bar_label(bars, label_type="center", color="#ffffff")
    ax.xaxis.set_visible(False)
    ax.tick_params(axis="y", length=0)

    for spine in ax.spines.values():
        spine.set_visible(False)

    plt.show()


def show_vote_by_restaurant_type():
    restaurant_types_vote = df.groupby("listed_in(type)")["votes"].sum().reset_index()
    print(restaurant_types_vote)

    ax = restaurant_types_vote.plot(
        kind="line", x="listed_in(type)", y="votes", marker="o", markersize=8
    )
    hide_spines(ax, ["right", "top", "bottom"])

    ax.tick_params(axis="both", length=0)
    ax.xaxis.set_visible(False)
    points_data = list(
        zip(
            ax.lines[0].get_xdata(),
            ax.lines[0].get_ydata(),
            restaurant_types_vote["listed_in(type)"],
        )
    )

    for x, y, label in points_data:
        ax.text(
            x,
            y + 500,
            str(label).capitalize(),
            ha="center",
            va="bottom",
        )

    plt.show()


def determine_max_voted_restaurant():
    max_vote = df["votes"].max()
    restaurant_with_max_vote = df.loc[df["votes"] == max_vote, "name"]
    print(f"The restaurant with max vote:\n {restaurant_with_max_vote}")


def show_online_order_availability():
    online_order_avail = df["online_order"].value_counts().reset_index()
    online_order_avail.plot(kind="barh", x="online_order", y="count")
    plt.show()


def analyzing_ratings():
    rating = df["rate"].astype(float)
    ax = rating.plot(kind="hist", bins=5)
    ax.set_xlabel("Stars rating")
    ax.set_ylabel("Number of restaurants")
    ax.set_title("Number of restaurants by rating number")
    hide_spines(ax, ["top", "right"])
    plt.show()


def showing_preferred_approx_cost():
    approx_cost = (
        df["approx_cost(for two people)"].value_counts().reset_index().sort_values(ascending=False, by="approx_cost(for two people)")
    )
    ax = approx_cost.plot(kind="barh", y="approx_cost(for two people)", x="count")
    hide_spines(ax, ["top", "right"])
    plt.show()

def compare_online_offline_restaurant_rate():
    ax = df.boxplot(by='online_order', column='rate')
    hide_spines(ax, ["top", "right"])
    plt.show()

def show_order_mode_by_restaurant_type():
    pivot_table = df.pivot_table(index='listed_in(type)', columns='online_order', fill_value=0, aggfunc='size')
    plt.imshow(pivot_table.values, cmap='coolwarm', interpolation='none')
    plt.colorbar(label='Count')

    plt.xticks(range(len(pivot_table.columns)), pivot_table.columns)
    plt.yticks(range(len(pivot_table.index)), pivot_table.index)

    for i in range(len(pivot_table.columns)):
        for j in range(len(pivot_table.index)):
            value = round(pivot_table.iloc[j, i], 2)
            plt.text(i, j, str(value), ha='center', va='center', color='white')

    plt.show()

def main():
    preprocess_data()
    # show_restaurant_type_summary()
    # show_vote_by_restaurant_type()
    # determine_max_voted_restaurant()
    # show_online_order_availability()
    # showing_preferred_approx_cost()
    # compare_online_offline_restaurant_rate()
    # show_order_mode_by_restaurant_type()


if __name__ == "__main__":
    main()
