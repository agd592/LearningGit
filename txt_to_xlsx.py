import pandas as pd

# Example for a comma-separated .txt file
df = pd.read_csv('output.txt', delimiter=',')  # Use '\t' for tab-delimited

# Write to Excel
df.to_excel('batch1_promising.xlsx', index=False)
