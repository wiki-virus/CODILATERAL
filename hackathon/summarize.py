import csv
from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

input_csv = "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\cpc_sections.csv"
output_csv = "C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\cpc_sections_summarized.csv"

with open(input_csv, mode='r', encoding='utf-8') as infile, open(output_csv, mode='w', newline='', encoding='utf-8') as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ["Summary"]  # Add new column for summaries
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        description = row.get("Description", "")
        if description:
            summary = summarizer(description, max_length=100, min_length=30, do_sample=False)[0]['summary_text']
            print(f"Original: {description}\nSummary: {summary}\n")
            row["Summary"] = summary
        else:
            row["Summary"] = "No description available"

        writer.writerow(row)

print("Summarization complete! Check the updated CSV.")
