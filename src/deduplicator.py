
import pandas as pd

def deduplicate_records(df):
    # Sort by longest resume first (keep most complete version)
    df = df.sort_values(by="raw_text", key=lambda x: x.str.len(), ascending=False)

    # Drop duplicates based on email
    df = df.drop_duplicates(subset=["email"], keep="first")

    df.reset_index(drop=True, inplace=True)

    return df
