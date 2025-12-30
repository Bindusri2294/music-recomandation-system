import pandas as pd

def recommend_songs(mood):
    df = pd.read_csv("dataset/telugu_songs_dataset.csv")
    recommendations = df[df['mood'] == mood]
    return recommendations[['song_name', 'artist', 'movie']].head(5)
