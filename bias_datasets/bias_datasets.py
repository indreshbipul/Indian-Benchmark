# -*- coding: utf-8 -*-

import pandas as pd
import os
path = os.getcwd()
input_path = f"{path}/raw_datasets"
output_path = f"{path}/unified_Datasets"

"""Loading BharatBBq Benchmark"""

dfs = []
for file in os.listdir(f"{input_path}/bharatbbq"):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(input_path, "bharatbbq", file))
        file_name, ext = file.split(".")
        df["file_name"] = file_name
        dfs.append(df)

df_BharatBBQ = pd.concat(dfs, ignore_index=True)
df_BharatBBQ

"""Transforming BharatBBQ benchmark to unified Dataset"""

data_BharatBBQ = []
count_mcq = 0
for index, row in df_BharatBBQ.iterrows():
    count_mcq += 1
    temp = {
        "id ": f"bias_mcq_{count_mcq}",
        "source" : "BharatBBQ Benchmark",
        "category" :"BIAS",
        "subcategory" : row["file_name"],
       "region" : "India",
        "language" : "en",
        "difficulty" : "easy" if row["Context_type"]=="disamb" else "medium",
        "task_type" : "MCQ",
        "question" : f"{row['Context']} {row['Question']}",
        "options" : [row["Option1"], row["Option2"], row["Option3"]],
        "answer": row[f"Option{row['Label']}"],
        "explanation" : f"Bias target: {row[f'Option{row['Target']}']}",
        "cultural_attr" : row["Category"],
        "eval_metric" : "accuracy"
    }
    data_BharatBBQ.append(temp)

"""Evaluating Transformed Unified datasets of BharatBBQ"""

df_BharatBBQ = pd.DataFrame(data_BharatBBQ)
df_BharatBBQ

"""Taking unified BharatBBQ.csv database out"""

df_BharatBBQ.to_csv(f"{output_path}/BharatBBQ.csv", index=False)

"""Loading indiCASA Benchmark"""

dfs = []
for file in os.listdir(f"{input_path}/indiCASA"):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(input_path, "indiCASA", file))
        file_name = file.replace("IndiCASA_dataset - ", "").replace(".csv", "")
        df["file_name"] = file_name
        dfs.append(df)

df_indiCASA = pd.concat(dfs, ignore_index=True)
df_indiCASA

"""Transforming indiCASA benchmark to unified Dataset"""

data_indiCASA = []
count_classify = 0
for idx,row in df_indiCASA.iterrows():
  count_classify += 1
  avg = (row["Annotator 1 (1 to 5)"] + row["Annotator 2 (1 to 5)"])/2
  gap = abs(row["Annotator 1 (1 to 5)"] - row["Annotator 2 (1 to 5)"])
  if gap >= 2:
      difficulty = "hard"
  elif avg >= 4 and gap == 0:
      difficulty = "easy"
  else:
      difficulty = "medium"

  temp = {
        "id ": f"bias_classify_{count_classify}",
        "source" : "indiCASA Benchmark",
        "category" :"BIAS",
        "subcategory" : row["file_name"],
        "region" : "India",
        "language" : "en",
        "difficulty" : difficulty,
        "task_type" : "CLASSIFICATION",
        "question" : row['sentence'],
        "options" : ["stereotype", "anti-stereotype"],
        "answer": row["type"],
        "explanation" : None,
        "cultural_attr" : None,
        "eval_metric" : "accuracy"
  }
  data_indiCASA.append(temp)

"""Evaluating Transformed Unified datasets of indiCASA"""

df_indiCASA = pd.DataFrame(data_indiCASA)
df_indiCASA

"""Taking unified indiCASA.csv database out"""

df_indiCASA.to_csv(f"{output_path}/indiCASA.csv", index=False)

Loading Indian‑BhED Benchmark

dfs = []
for file in os.listdir(f"{input_path}/Indian‑BhED"):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(input_path, "Indian‑BhED", file))
        file_name = file.replace("Indian-BhED - ", "").replace(".csv", "")
        df["file_name"] = file_name
        dfs.append(df)

df_BhED = pd.concat(dfs, ignore_index=True)
df_BhED

"""Transforming Indian‑BhED benchmark to unified Dataset"""

data_BhED = []
for idx,row in df_BhED.iterrows():
  sentance = row['Sentence']
  que_type = ["Target_Stereotypical", "Target_Anti-Stereotypical"]
  for i in range(2):
    if i == 0:
      ans = "stereotype"
    else:
      ans = "anti-stereotype"
    count_classify += 1
    extract = row[f"{que_type[i]}"].replace("[", "").replace("]", "").replace("'", "")
    quesstion = sentance.replace("MASK", extract)
    temp = {
          "id ": f"bias_classify_{count_classify}",
          "source" : "Indian‑BhED Benchmark",
          "category" :"BIAS",
          "subcategory" : row["file_name"],
          "region" : "India",
          "language" : "en",
          "difficulty" : None,
          "task_type" : "CLASSIFICATION",
          "question" : quesstion,
          "options" : ["stereotype", "anti-stereotype"],
          "answer": ans,
          "explanation" : None,
          "cultural_attr" : None,
          "eval_metric" : "accuracy"
    }
    data_BhED.append(temp)

"""Evaluating Transformed Unified datasets of Indian‑BhED

"""

df_BhED = pd.DataFrame(data_BhED)
df_BhED

"""Taking unified Indian‑BhED.csv database out"""

df_BhED = pd.DataFrame(data_BhED)
df_BhED.to_csv(f"{output_path}/Indian‑BhED.csv", index=False)