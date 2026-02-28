import pandas as pd
from sqlalchemy import create_engine

# Load Data
df = pd.read_csv("data/HR_Job_Placement_Dataset.csv")

# MySQL Connection
engine = create_engine(
    "mysql+mysqlconnector://root:Test%40123@localhost/hr_analytics"
)

# Store Data
df.to_sql("job_candidates", engine, 
          if_exists="replace", index=False)

print("Data stored successfully in MySQL!")
