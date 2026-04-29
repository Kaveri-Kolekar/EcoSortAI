import pandas as pd
import matplotlib.pyplot as plt
import os

LOG_FILE = "detections.csv"

def load_data():
    if not os.path.exists(LOG_FILE):
        print("No detections.csv file found.")
        return None

    df = pd.read_csv(LOG_FILE)
    return df


def show_statistics(df):
    print("\n========== SMART ECOSORT DASHBOARD ==========\n")

    total = len(df)
    print(f"Total Detections: {total}")

    if total == 0:
        print("No data available.")
        return

    most_common = df["waste_type"].value_counts().idxmax()
    print(f"Most Detected Waste: {most_common}")

    print("\nWaste Distribution:")
    print(df["waste_type"].value_counts())


def plot_waste_distribution(df):
    counts = df["waste_type"].value_counts()

    plt.figure()
    counts.plot(kind="bar")
    plt.title("Waste Type Distribution")
    plt.xlabel("Waste Type")
    plt.ylabel("Count")
    plt.show()


def plot_daily_trend(df):
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.date

    daily_counts = df.groupby("date").size()

    plt.figure()
    daily_counts.plot(kind="line")
    plt.title("Daily Detection Trend")
    plt.xlabel("Date")
    plt.ylabel("Number of Detections")
    plt.show()


def main():
    df = load_data()

    if df is None or df.empty:
        return

    show_statistics(df)
    plot_waste_distribution(df)
    plot_daily_trend(df)


if __name__ == "__main__":
    main()