import pandas as pd

# List of files with their encoding and separator
files = [
    ('data1.csv', 'cp1252', ','),  # CSV, CP-1252
    ('data2.csv', 'utf-8', ','),   # CSV, UTF-8
    ('data3.txt', 'utf-16', '\t')  # Tab-separated, UTF-16
]

# Symbols to match
target_symbols = ['’', '›', 'œ']  # note the curly apostrophe ’

total_sum = 0

for filename, encoding, sep in files:
    # Read file
    df = pd.read_csv(filename, encoding=encoding, sep=sep)
    
    # Strip whitespace from symbols
    df['symbol'] = df['symbol'].astype(str).str.strip()
    
    # Ensure value is numeric
    df['value'] = pd.to_numeric(df['value'], errors='coerce')
    
    # Filter and sum
    total_sum += df[df['symbol'].isin(target_symbols)]['value'].sum()

print("Total sum:", total_sum)
