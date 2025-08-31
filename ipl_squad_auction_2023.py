import pandas as pd
import matplotlib.pyplot as plt
from utils import hide_spines
import numpy as np

df = pd.read_csv("data/IPL_Squad_2023_Auction_Dataset.csv")


def preprocess():
    df.drop(columns=["Unnamed: 0"], inplace=True)
    df["Base Price"] = pd.to_numeric(df["Base Price"], errors="coerce")


def show_the_highest_value_players():
    # top 3 players
    highest_value_players = (
        df[["Cost IN $ (000)", "Player's List"]]
        .sort_values(by="Cost IN $ (000)", ascending=False)
        .head(3)
    )
    print(f"Highest value players: \n{highest_value_players}")


def plot_bar_spending_teams():
    spending_each_team = (
        df.groupby("Team")["COST IN ₹ (CR.)"]
        .sum()
        .reset_index()
        .sort_values(ascending=True, by="COST IN ₹ (CR.)")
    )
    ax = spending_each_team.plot(
        kind="barh", x="Team", y="COST IN ₹ (CR.)", figsize=(10, 5)
    )
    hide_spines(ax, ["top", "right", "bottom"])
    ax.tick_params(axis="both", length=0)

    ax.xaxis.set_visible(False)
    ax.legend(loc="lower right")
    for bar in ax.patches:
        width = bar.get_width()
        if width == 0:
            ax.text(
                width + 1,
                bar.get_y() + bar.get_height() / 2,
                str(width),
                color="black",
                va="center",
                ha="center",
            )
        else:
            ax.text(
                width - 1,
                bar.get_y() + bar.get_height() / 2,
                str(width),
                color="white",
                va="center",
                ha="center",
            )
    plt.show()


def show_the_cheapest_value_players():
    # top 10 cheapest value players
    cheapest_value_players = (
        df[["Cost IN $ (000)", "Player's List", "Team"]]
        .sort_values(by="Cost IN $ (000)")
        .head(10)
    )
    print(f"Highest value players: \n{cheapest_value_players}")


def show_unsold_bowler_with_base_price():
    query = df.loc[
        (df["TYPE"] == "BOWLER") & (df["Team"] == "Unsold"),
        ["Player's List", "Base Price"],
    ].fillna(0)
    print(f"Number of unsold bowler: {len(query.values)}")
    print(
        f"Base Price range: {query['Base Price'].values.min():,}-{query['Base Price'].values.max():,}"
    )


def show_unsold_players_number():
    num_unsold_players = df.loc[df["Team"] == "Unsold", "Team"].count()
    print(f"Number of unsold player: {num_unsold_players}")


def majorly_unsold_player_types():
    majorly_unsold_play_types = df.loc[df["Team"] == "Unsold", "TYPE"].value_counts()
    print(f"Majorly_unsold_player_types {majorly_unsold_play_types}")


def show_three_players_gujrat_picked():
    def isGujaratTeam(x: str):
        return x.lower().find("gujarat") != -1

    gujrat_players = df.loc[(df["Team"].map(isGujaratTeam)), "Player's List"].head(3)
    print(f"Three new players Gujrat picked: {gujrat_players}")


def total_spending_by_all_teams():
    total_spending = df["Cost IN $ (000)"].sum()
    print(
        f"The total amount of money spent by all teams in the auction is {total_spending * 1000:,}"
    )


def show_spending_mumbai_indian_bar_plot():
    mumbai_spending = (
        df.loc[df["Team"] == "Mumbai Indians", :]
        .groupby("TYPE")["COST IN ₹ (CR.)"]
        .sum()
        .reset_index()
        .sort_values(by="COST IN ₹ (CR.)")
    )
    ax = mumbai_spending.plot(kind="barh", y="COST IN ₹ (CR.)", x="TYPE")
    ax.xaxis.set_visible(False)
    ax.legend(loc="lower right")
    hide_spines(ax, ["top", "bottom", "right"])
    ax.set_ylabel("Player In Type")
    ax.set_title("Spending of mumbai indian team on every type of players")

    for bar in ax.patches:
        bar_width = bar.get_width()
        ax.text(
            bar_width + 0.65,
            bar.get_y() + bar.get_height() / 2,
            str(bar_width),
            va="center",
            ha="center",
            color="black",
        )

    plt.show()


def show_distribution_of_cost_in_cr():
    dist_of_cost = df["COST IN ₹ (CR.)"].value_counts()
    min_cost = df["COST IN ₹ (CR.)"].min()
    max_cost = df["COST IN ₹ (CR.)"].max()
    dist_of_cost.plot.hist(bins=np.arange(min_cost, max_cost, 2.5))
    plt.show()


def show_count_players_of_type():
    player_of_type = df["TYPE"].value_counts().reset_index()
    ax = player_of_type.plot.barh(y="count", x="TYPE")
    hide_spines(ax, ["bottom", "top", "right"])
    ax.xaxis.set_visible(False)
    ax.tick_params(axis="y", length=0)
    for bar in ax.patches:
        bar_width = bar.get_width()
        ax.text(
            bar_width + 4,
            bar.get_y() + bar.get_height() / 2,
            str(bar_width),
            ha="center",
            va="center",
        )
    plt.show()


def main():
    preprocess()
    # show_the_highest_value_players()
    # show_the_cheapest_value_players()
    # plot_bar_spending_teams()
    # show_unsold_bowler_with_base_price()
    # show_unsold_players_number()
    # majorly_unsold_player_types()
    # show_three_players_gujrat_picked()
    # total_spending_by_all_teams()
    # show_spending_mumbai_indian_bar_plot()
    # show_distribution_of_cost_in_cr()
    # show_count_players_of_type()


if __name__ == "__main__":
    main()
