import pandas as pd

questions_df = pd.read_csv("data/Questions.csv", encoding="latin1")
answers_df = pd.read_csv("data/Answers.csv", encoding="latin1")
tags_df = pd.read_csv("data/Tags.csv", encoding="latin1")

print("Questions Columns:")
print(questions_df.columns)

print("\nAnswers Columns:")
print(answers_df.columns)

print("\nTags Columns:")
print(tags_df.columns)

print("\nQuestions Sample:")
print(questions_df.head(2))

print("\nAnswers Sample:")
print(answers_df.head(2))