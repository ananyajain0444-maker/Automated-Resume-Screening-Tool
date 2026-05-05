import pandas as pd

def rank_candidates(names, scores):
    df = pd.DataFrame({
        "Resume": names,
        "Score": scores
    })

    df = df.sort_values(by="Score", ascending=False)

    df["Decision"] = df["Score"].apply(
        lambda x: "Shortlisted" if x >= 0.3 else "Rejected"
    )

    return df