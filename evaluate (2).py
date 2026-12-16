# Testing phase. Usage:  python evaluate.py            (uses questions.csv)
#                        python evaluate.py old.csv    (compare another file)
import sys
import pandas as pd
from bot import DoubtBot

path = sys.argv[1] if len(sys.argv) > 1 else "questions.csv"
bot = DoubtBot(path)
base = pd.read_csv("questions.csv" if path == "questions.csv" else path)
answer_of = dict(zip(base["question"], base["answer"]))

# (what a student might type, the base question that SHOULD be answered, or None if it should be rejected)
tests = [
 ("how can i load a csv into pandas", "How do I read a CSV file in pandas?"),
 ("show first 5 rows of dataframe", "How do I see the first few rows of a DataFrame?"),
 ("what is the difference between loc and iloc", "What is the difference between loc and iloc?"),
 ("remove null values from dataframe", "How do I remove rows with missing values?"),
 ("make a bar graph", "How do I draw a bar chart in matplotlib?"),
 ("how to put a heading on my graph", "How do I add a title and axis labels to a plot?"),
 ("what is a primary key in dbms", "What is a primary key?"),
 ("difference between where and having", "What is the difference between WHERE and HAVING?"),
 ("how to join two tables", "What is a join in SQL?"),
 ("tuple vs list", "What is the difference between a list and a tuple?"),
 ("ModuleNotFoundError no module named pandas", "How do I fix a ModuleNotFoundError?"),
 ("what is the capital of france", None),
 # fresh questions written in new wording
 ("how do i get rid of NaN values", "How do I remove rows with missing values?"),
 ("plot a line graph using matplotlib", "How do I draw a line chart in matplotlib?"),
 ("how to find average marks of each class", "How do I group data in pandas?"),
 ("save my chart as a picture", "How do I save a plot as an image?"),
 ("what does insert command do in mysql", "How do I insert data into a table?"),
 ("what is the use of describe function", "What does describe() do in pandas?"),
 ("how do i rename a dataframe column", "How do I rename a column in pandas?"),
 ("write a pandas program to merge two tables", "How do I merge or join two DataFrames?"),
 ("what is python", "What is Python?"),
 ("what is syntax error", "What is a syntax error?"),
 ("explain pandas library", "What is pandas?"),
 ("meaning of csv", "What is a CSV file?"),
 ("what is degree of a table", "What are degree and cardinality of a table?"),
 ("who is the prime minister of india", None),
 ("how to cook rice", None),
 ("best pizza recipe", None),
]
correct = 0
for q, expected in tests:
    ans, topic, score = bot.ask(q)
    ok = (ans is None) if expected is None else (expected in answer_of and ans == answer_of[expected])
    correct += ok
    print(("PASS" if ok else "FAIL"), f"{score:.2f}", "|", q)
print(f"\nFile: {path}   Accuracy: {correct}/{len(tests)} = {correct/len(tests):.0%}")
