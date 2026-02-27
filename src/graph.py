import pandas as pd
import networkx as nx

def build_behavior_graph(df: pd.DataFrame, max_books: int | None = None):
    if max_books is not None:
        df = df.head(max_books)

    G = nx.Graph()