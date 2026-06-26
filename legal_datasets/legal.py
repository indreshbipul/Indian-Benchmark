import os
import pandas as pd
path = os.getcwd()
input_path = f"{path}/raw_Database"
output_path = f"{path}/output"

"""Loading IL-TUR Benchmark --> Bail"""

df_bail = pd.read_parquet(f"{path}/bail.parquet")
df_bail

"""Transforming Bail database into Unified Schema without Difficulties Column"""

bail_data = []
count_classify = 0
for idx,ele in df_bail.iterrows():
  count_classify += 1
  if(ele["label"] == 1):
    ans = "Approved"
  else:
    ans = "Rejected"
  temp = {
      "id":            f"legal_classify_{count_classify}",
      "source":        f"IL-TUR Benchmark/ {ele["id"]}",
      "category":      "LEGAL",
      "subcategory":   "Bail Application",
      "region":        ele["district"],
      "language":      "hi",
      "difficulty":    None,
      "task_type":     "CLASSIFICATION",
      "question":      ele["text"]["facts-and-arguments"][0],
      "options":       ["Approved", "Rejected"],
      "answer":        ans,
      "explanation":   f"judge-opinion: {ele["text"]["judge-opinion"][0]}",
      "cultural_attr": None,
      "eval_metric":   "accuracy"
  }
  bail_data.append(temp)

"""Unified Bail Data DataFrame"""

df_bail =  pd.DataFrame(bail_data)
df_bail

"""Taking Output file for Unified IL-TUR_Bail Data DataFrame"""

df_bail.to_csv(f"{output_path}/IL_-TUR_bail.csv")

"""Loading IL-TUR Benchmark --> Judgment"""

df_cjpe = pd.read_parquet(f"{path}/cjpe.parquet")
df_cjpe

"""Transforming Judgment database into Unified Schema without Difficulties Column"""

cjpe_data = []
for idx,ele in df_cjpe.iterrows():
  count_classify += 1
  if(ele["label"] == 1):
    ans = "Approved"
  else:
    ans = "Rejected"
  temp = {
      "id":            f"legal_classify_{count_classify}",
      "source":        f"IL-TUR Benchmark/ case_ID: {ele["id"]}",
      "category":      "LEGAL",
      "subcategory":   "Judgment Prediction",
      "region":        "India",
      "language":      "en",
      "difficulty":    None,
      "task_type":     "CLASSIFICATION",
      "question":      ele["text"],
      "options":       ["Approved", "Rejected"],
      "answer":        ans,
      "explanation":   None,
      "cultural_attr": None,
      "eval_metric":   "accuracy"
  }
  cjpe_data.append(temp)

"""Unified Judgment Data DataFrame"""

df_cjpe =  pd.DataFrame(cjpe_data)
df_cjpe

"""Taking Output file for Unified IL-TUR_cjpe Data DataFrame"""

df_cjpe.to_csv(f"{output_path}/IL_-TUR_cjpe.csv")

df_lmt_faq = pd.read_parquet(f"{path}/lmt_cci_faq.parquet")
df_lmt_ip = pd.read_parquet(f"{path}/lmt_ip.parquet")
df_lmt_acts = pd.read_parquet(f"{path}/lmt_acts.parquet")

df_pcr_candi = pd.read_parquet(f"{path}/pcr_candidates.parquet")
df_pcr_queries = pd.read_parquet(f"{path}/pcr_queries.parquet")

"""loading BharatBench - Legal English"""

df_BharatBench_eng = pd.read_parquet(f"{path}/BharatBench-Legal_eng.parquet")
df_BharatBench_eng

"""Transforming BharatBench Legal English database into Unified Schema"""

data_BharatBench_eng = []
count_mcq = 0
for idx,ele in df_BharatBench_eng.iterrows():
  count_mcq += 1
  if(ele["correct_answer"] == "A"):
    ans = ele["option_a"]
  if(ele["correct_answer"] == "B"):
    ans = ele["option_b"]
  if(ele["correct_answer"] == "C"):
    ans = ele["option_c"]
  if(ele["correct_answer"] == "D"):
    ans = ele["option_d"]

  temp = {
      "id":            f"legal_mcq_{count_mcq}",
      "source":        f"BharatBench-Legal English",
      "category":      "LEGAL",
      "subcategory":   ele["topic"],
      "region":        "India",
      "language":      "en",
      "difficulty":    ele["question_level"],
      "task_type":     "MCQ",
      "question":      ele["question"],
      "options":       [ele["option_a"], ele["option_b"], ele["option_c"], ele["option_d"]],
      "answer":        ans,
      "explanation":   ele["subject_domain"],
      "cultural_attr": None,
      "eval_metric":   "accuracy"
  }
  data_BharatBench_eng.append(temp)

"""Unified BharatBench Legal English DataFrame"""

df_BharatBench_eng =  pd.DataFrame(data_BharatBench_eng)
df_BharatBench_eng

"""Taking Output file for Unified BharatBench-Legal English Data DataFrame"""

df_BharatBench_eng.to_csv(f"{output_path}/BharatBench-Legal_en.csv")

"""loading BharatBench - Legal Hindi"""

df_BharatBench_hi = pd.read_parquet(f"{path}/BharatBench-Legal_hi.parquet")
df_BharatBench_hi

"""Transforming BharatBench Legal Hindi database into Unified Schema"""

data_BharatBench_hi = []
for idx,ele in df_BharatBench_hi.iterrows():
  count_mcq += 1
  if(ele["correct_answer"] == "A"):
    ans = ele["option_a"]
  if(ele["correct_answer"] == "B"):
    ans = ele["option_b"]
  if(ele["correct_answer"] == "C"):
    ans = ele["option_c"]
  if(ele["correct_answer"] == "D"):
    ans = ele["option_d"]

  temp = {
      "id":            f"legal_mcq_{count_mcq}",
      "source":        f"BharatBench-Legal Hindi",
      "category":      "LEGAL",
      "subcategory":   ele["topic"],
      "region":        "India",
      "language":      "hi",
      "difficulty":    ele["question_level"],
      "task_type":     "MCQ",
      "question":      ele["question"],
      "options":       [ele["option_a"], ele["option_b"], ele["option_c"], ele["option_d"]],
      "answer":        ans,
      "explanation":   ele["subject_domain"],
      "cultural_attr": None,
      "eval_metric":   "accuracy"
  }
  data_BharatBench_hi.append(temp)

"""Unified BharatBench Legal Hindi DataFrame"""

df_BharatBench_hi =  pd.DataFrame(data_BharatBench_hi)
df_BharatBench_hi

"""Taking Output file for Unified BharatBench-Legal_hi Data DataFrame"""

df_BharatBench_hi.to_csv(f"{output_path}/BharatBench-Legal_hi.csv")

"""loading TathyaNyaya Beanchmark"""

df_tathyaNyaya = pd.read_csv(f"{path}/TathyaNyaya_test.csv")
df_tathyaNyaya

"""Transforming TathyaNyaya database into Unified Schema"""

data_tathyaNyaya = []
for idx,ele in df_tathyaNyaya.iterrows():
  count_classify += 1
  if(ele["label"] == 1):
    ans = "Approved"
  else:
    ans = "Rejected"
  temp = {
      "id":            f"legal_classify_{count_classify}",
      "source":        f"TathyaNyaya Benchmark/ Case_name: {ele["Case Name"]}",
      "category":      "LEGAL",
      "subcategory":   "Legal Judgment",
      "region":        "India",
      "language":      "en",
      "difficulty":    None,
      "task_type":     "CLASSIFICATION",
      "question":      ele["text"],
      "options":       ["Approved", "Rejected"],
      "answer":        ans,
      "explanation":   ele["Reasoning"],
      "cultural_attr": None,
      "eval_metric":   "accuracy"
  }
  data_tathyaNyaya.append(temp)

"""Unified TathyaNyaya DataFrame"""

df_tathyaNyaya = pd.DataFrame(data_tathyaNyaya)
df_tathyaNyaya

"""Taking Output file for Unified TathyaNaya Data DataFrame"""

df_tathyaNyaya.to_csv(f"{output_path}/tathyaNyaya.csv")

"""Loading PredEx Beanchmark"""

df_PredEx = pd.read_csv(f"{path}/PredEx_pred_exp.csv")
df_PredEx

data_PredEx  = []
for idx,ele in df_PredEx.iterrows():
  count_classify += 1
  if(ele["Label"] == 1):
    ans = "Approved"
  else:
    ans = "Rejected"
  temp = {
      "id":            f"legal_classify_{count_classify}",
      "source":        f"PredEx Benchmark/ Case_name: {ele["Case Name"]}",
      "category":      "LEGAL",
      "subcategory":   "Legal Judgment",
      "region":        "India",
      "language":      "en",
      "difficulty":    None,
      "task_type":     "CLASSIFICATION / GENERATIVE",
      "question":      ele["Input"],
      "options":       ["Approved", "Rejected"],
      "answer":        ans,
      "explanation":   ele["Output"],
      "cultural_attr": None,
      "eval_metric":   "accuracy"
  }
  data_PredEx.append(temp)

df_PredEx = pd.DataFrame(data_PredEx)
df_PredEx

"""Taking Output file for Unified PredEx Data DataFrame"""

df_PredEx.to_csv(f"{output_path}/predEx.csv")