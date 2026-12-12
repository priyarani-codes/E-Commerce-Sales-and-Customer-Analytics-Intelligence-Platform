
import pandas as pd
import matplotlib.pyplot as plt

# Load RFM analysis results
df = pd.read_csv("data/customer_rfm_analysis.csv")

# Count customers in each segment
segment_counts = df["Customer_Segment"].value_counts()

# Create bar chart
plt.figure(figsize=(10, 6))
segment_counts.plot(kind="bar")

plt.title("Customer Segmentation Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()

# Save chart
plt.savefig("data/customer_segmentation_chart.png", dpi=300)

# Display chart
plt.show()

print("Customer Segmentation Chart Created Successfully!")
print(segment_counts)
