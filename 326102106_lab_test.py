# Question 2

import pandas as pd

# Facebook dataset
facebook = pd.read_csv(
    "data/facebook_combined.txt",
    sep=" ",
    header=None
)

facebook.columns = ["User1", "User2"]

# Youtube dataset
youtube = pd.read_csv(
    "data/com-youtube.ungraph.txt",
    sep=r"\s+",
    comment="#",
    header=None,
    nrows=50000
)

youtube.columns = ["User1", "User2"]

print("Facebook Sample")
print(facebook.head())

print("\nYoutube Sample")
print(youtube.head())


# Question 3

import networkx as nx
import numpy as np

# Create graphs
facebook_graph = nx.from_pandas_edgelist(facebook, "User1", "User2")
youtube_graph = nx.from_pandas_edgelist(youtube, "User1", "User2")

fb_degrees = [d for n, d in facebook_graph.degree()]
yt_degrees = [d for n, d in youtube_graph.degree()]

def summary_stats(degrees):

    stats = {
        "Mean": float(np.mean(degrees)),
        "Minimum": int(np.min(degrees)),
        "Maximum": int(np.max(degrees)),
        "Std Dev": float(np.std(degrees))
    }

    return stats

print("\nFacebook Statistics")
print(summary_stats(fb_degrees))

print("\nYoutube Statistics")
print(summary_stats(yt_degrees))


# Question 4

class SocialNetwork:

    def __init__(self, dataframe):
        self.df = dataframe
        self.graph = nx.from_pandas_edgelist(dataframe, "User1", "User2")

    def top_influencers(self, k=10):

        degrees = dict(self.graph.degree())

        sorted_nodes = sorted(
            degrees.items(),
            key=lambda x: x[1],
            reverse=True
        )

        return sorted_nodes[:k]


# Create objects 

facebook_net = SocialNetwork(facebook)
youtube_net = SocialNetwork(youtube)

print("\nTop Facebook Influencers")
print(facebook_net.top_influencers())

print("\nTop Youtube Influencers")
print(youtube_net.top_influencers())


# File handling

with open("results.txt", "w") as file:

    file.write("Facebook Statistics\n")
    file.write(str(summary_stats(fb_degrees)))

    file.write("\n\nYoutube Statistics\n")
    file.write(str(summary_stats(yt_degrees)))

    file.write("\n\nTop Facebook Influencers\n")
    file.write(str(facebook_net.top_influencers()))

    file.write("\n\nTop Youtube Influencers\n")
    file.write(str(youtube_net.top_influencers()))