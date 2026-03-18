import pandas as pd


def load_data(path):

    data = pd.read_csv(path, parse_dates=["Timestamp"])

    return data


def average_rating_per_course(data):

    return data.groupby("Course Name")["Rating"].mean()


def review_count(data):

    return data.groupby("Course Name")["Rating"].count()