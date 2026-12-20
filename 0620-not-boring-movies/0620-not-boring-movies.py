import pandas as pd

def not_boring_movies(cinema: pd.DataFrame) -> pd.DataFrame:
    filtered_df = cinema[(cinema['id'] % 2 != 0) & (cinema['description'] != 'boring')]
    sorted_df = filtered_df.sort_values(by='rating', ascending=False)
    return sorted_df

