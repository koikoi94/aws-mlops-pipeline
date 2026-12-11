
import boto3

s3 = boto3.client("s3", region_name="eu-north-1")

response = s3.list_objects_v2(
    Bucket="croy-project-1",
    Prefix="raw/"
)

for obj in response.get("Contents", []):
    print(obj["Key"])
