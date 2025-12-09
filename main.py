import pandas as pd

df = pd.DataFrame({
    'A':[1,2,3],
    'B':[4,5,6]
})

# Make two same tables
df1 = df.copy()
df2 = df.copy()

print(df1)
print(df2)
