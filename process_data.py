import boto3
import pandas as pd
import logging

# Logging configuration
logger = logging.getLogger(__name__)

logging.basicConfig(
    filename="pipeline.log",
    encoding="utf-8",
    level=logging.INFO
)

s3 = boto3.client("s3", region_name="eu-north-1")
s3.download_file('croy-project-1', 'raw/iris.csv', 'iris.csv')

logger.info('Dataset dowmloaded successfully')


# Load the downloaded dataset
df = pd.read_csv("iris.csv")

# Check the dataset
print("Original shape:", df.shape)
print("Missing values:", df.isnull().sum())

# Clean the dataset
df = df.dropna()
df = df.drop_duplicates()

# Create a new feature
df["petal_area"] = df["petal_length"] * df["petal_width"]

# Save processed dataset locally
df.to_csv("iris_processed.csv", index=False)

print("Processed shape:", df.shape)
logger.info("Data processing completed!")

# Validate processed dataset
assert not df.empty, "Dataset is empty"
assert df.isnull().sum().sum() == 0, "Missing values found"
assert "petal_area" in df.columns, "Feature missing"
assert (df["petal_area"] > 0).all(), "Invalid petal area"

logger.info("Data validation passed")

# Upload processed data to S3
s3.upload_file(
    "iris_processed.csv",
    "croy-project-1",
    "processed/iris_processed.csv")
    
logger.info("Data processing completed: %d rows", len(df))