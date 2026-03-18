
import os
import sys
import pandas as pd

# Define project root
project_root = "."

from src.parser import parse_resume
from src.deduplicator import deduplicate_records
from src.feature_engineering import extract_skills, extract_experience


def ingest_resumes(folder_path):
    records = []

    for root, _, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            parsed = parse_resume(file_path)

            if parsed:
                text = parsed["raw_text"]

                parsed["skills"] = ", ".join(extract_skills(text))
                parsed["experience_years"] = extract_experience(text)

                records.append(parsed)

    df = pd.DataFrame(records)
    return df


if __name__ == "__main__":

    base_path = os.path.join(project_root, "raw_resumes")

    df = ingest_resumes(base_path)
    print("Total parsed:", len(df))

    df = deduplicate_records(df)
    print("After deduplication:", len(df))

    output_path = os.path.join(project_root, "data", "structured_resumes.csv")
    df.to_csv(output_path, index=False)

    print("Structured resume dataset with skills and experience created successfully.")
