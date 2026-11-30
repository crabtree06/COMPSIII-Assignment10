# Create your code here
import re
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('streaming_data.csv')
raw_month_count = df["month"].str.strip().value_counts()


completion_rate = df["completion_rate"].mean()

print("Your Year in Music Summary:")
print(f"Average Completion Rate: {completion_rate:.2f}")

total_time = df["duration_seconds"].sum()

print(f"Total Listening Time (seconds): {total_time}")

top_artists = df["artist"].value_counts().head(5)
print("\nTop Artists:")
print(top_artists)

top_songs = df["song"].value_counts().head(10)
print("\nTop Songs:")
print(top_songs)

top_genres = df["genre"].value_counts().head(5)
print("\nTop Genres:")
print(top_genres)

day_order = ["Sunday", "Monday", "Tuesday", "Wednesday",
             "Thursday", "Friday", "Saturday"]
month_order = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

days = df["day_of_week"].value_counts().reindex(day_order, fill_value=0)

print("\nSongs Listened to by Day:")
print(days)

month = raw_month_count.reindex(month_order, fill_value=0)
print("\nSongs Listened to by Month:")
print(month)

plt.figure(figsize=(9,5))
plt.bar(days.index, days.values)
plt.title("Songs Listened to by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Number of Plays")
plt.tight_layout()
plt.savefig("listening_by_day.png")
plt.close()

plt.figure(figsize=(11, 5))
plt.plot(month.index, month.values, marker="o")
plt.title("Songs Listened to by Month")
plt.xlabel("Month")
plt.ylabel("Number of Plays")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("listening_by_month.png")
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["duration_seconds"], bins=10, edgecolor="black")
plt.title("Distribution of Listening Durations")
plt.xlabel("Listening Duration (seconds)")
plt.ylabel("Number of Plays")
plt.tight_layout()
plt.savefig("listening_duration_histogram.png")
plt.close()