import pandas as pd
import os
from pathlib import Path                    
print('os.getcwd:', os.getcwd())
path = path = Path(__file__).parent / "CompanionRepository" / "xl" / "course_participants.xlsx"
print("Path", path) 
df = pd.read_excel(path)   
print(df) 