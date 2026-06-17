import boto3
from botocore.exceptions import ClientError
from config import region

def create_bucket(bucket_name):
    s3 = boto3.client("s3", region_name=region)

    try:
        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={"LocationConstraint": region}
        )
        print("bucket created:", bucket_name)

    except ClientError as e:
        error_code = e.response["Error"]["Code"]
        error_message = e.response["Error"]["Message"]

        print(f"Error Code: {error_code}")
        print(f"Error Message: {error_message}")
