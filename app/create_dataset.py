import pandas as pd

print("Loading files...")

questions = pd.read_csv("data/Questions.csv", encoding="latin1")
answers = pd.read_csv("data/Answers.csv", encoding="latin1")

print("Joining questions and answers...")

merged_data = questions.merge(
    answers,
    left_on="Id",
    right_on="ParentId",
    suffixes=("_question", "_answer")
)

final_data = merged_data[
    ["Title", "Body_question", "Body_answer"]
]

final_data.to_csv(
    "data/python_qa_dataset.csv",
    index=False
)

print("Dataset created successfully")
print("Total records:", len(final_data))

print(final_data.head())