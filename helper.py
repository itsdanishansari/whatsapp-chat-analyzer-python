from urlextract import URLExtract
import pandas as pd
from collections import Counter
import emoji

extractor = URLExtract()

def fetch_stats(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]


    num_messages = df.shape[0]


    words = []

    for message in df["message"]:
        words.extend(message.split())

    num_words = len(words)


    num_media_messages = df[
        df["message"].str.strip() == "<Media omitted>"
    ].shape[0]


    links = []

    for message in df["message"]:
        links.extend(extractor.find_urls(message))

    num_links = len(links)

    return num_messages, num_words, num_media_messages, num_links

def most_busy_users(df):

    # Top 5 users by message count
    x = df["user"].value_counts().head()


    percentage_df = (
        round(
            (df["user"].value_counts() / df.shape[0]) * 100,
            2
        )
        .reset_index()
    )

    percentage_df.columns = ["name", "percent"]

    return x, percentage_df

def most_common_words(selected_user, df):


    with open("stop_hinglish.txt", "r", encoding="utf-8") as f:
        stop_words = set(f.read().lower().split())


    if selected_user != "Overall":
        df = df[df["user"] == selected_user]


    temp = df[df["user"] != "group_notification"]


    temp = temp[
        temp["message"].str.strip() != "<Media omitted>"
    ]

    words = []

    for message in temp["message"]:

        for word in message.lower().split():


            word = word.strip(".,!?;:\"'()[]{}<>")

            if word and word not in stop_words:
                words.append(word)

    # Top 25 words
    most_common_df = pd.DataFrame(
        Counter(words).most_common(25),
        columns=["word", "count"]
    )

    return most_common_df

def emoji_helper(selected_user, df):


    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    emojis = []


    for message in df["message"]:
        emojis.extend(
            [character for character in message if character in emoji.EMOJI_DATA]
        )


    emoji_df = pd.DataFrame(
        Counter(emojis).most_common(),
        columns=["emoji", "count"]
    )

    return emoji_df

def monthly_timeline(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    timeline = (
        df.groupby(
            ["year", "month_num", "month"]
        )
        .count()["message"]
        .reset_index()
    )

    timeline["time"] = (
        timeline["month"]
        + "-"
        + timeline["year"].astype(str)
    )

    return timeline

def daily_timeline(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    daily = (
        df.groupby("only_date")
        .count()["message"]
        .reset_index()
    )

    return daily

def week_activity_map(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    return df["day_name"].value_counts()

def month_activity_map(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    return df["month"].value_counts()

def activity_heatmap(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    user_heatmap = (
        df.pivot_table(
            index="day_name",
            columns="period",
            values="message",
            aggfunc="count"
        )
        .fillna(0)
    )

    return user_heatmap

def create_wordcloud(selected_user, df):

    from wordcloud import WordCloud

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    temp = df[df["user"] != "group_notification"]

    temp = temp[
        temp["message"].str.strip() != "<Media omitted>"
    ]

    text = " ".join(temp["message"].astype(str))

    wordcloud = WordCloud(
        width=1000,
        height=500,
        background_color="white",
        collocations=False
    ).generate(text)

    return wordcloud

