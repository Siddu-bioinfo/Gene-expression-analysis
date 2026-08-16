import pandas as pd

# Read the gene expression CSV file
data = pd.read_csv("gene_expression.csv")

# Sort genes by expression level
top_genes = data.sort_values(by="Expression", ascending=False).head(10)

# Display top 10 expressed genes
print("Top 10 Expressed Genes:")
print(top_genes.to_string(index=False))