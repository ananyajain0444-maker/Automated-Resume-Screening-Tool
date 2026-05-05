import os
import matplotlib.pyplot as plt

def ensure_folders():
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("images", exist_ok=True)


def generate_images(df):
    os.makedirs("images", exist_ok=True)

    # 1️⃣ Bar Chart
    plt.figure()
    plt.bar(df["Resume"], df["Score"])
    plt.xticks(rotation=45)
    plt.title("Resume Scores")
    plt.tight_layout()
    plt.savefig("images/score_chart.png")
    plt.close()

    # 2️⃣ Pie Chart
    plt.figure()
    df["Decision"].value_counts().plot.pie(autopct="%1.1f%%")
    plt.title("Shortlist vs Rejected")
    plt.ylabel("")
    plt.savefig("images/shortlist_pie.png")
    plt.close()

    # 3️⃣ Histogram
    plt.figure()
    plt.hist(df["Score"], bins=5)
    plt.title("Score Distribution")
    plt.savefig("images/distribution.png")
    plt.close()