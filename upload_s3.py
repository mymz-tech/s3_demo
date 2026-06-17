import os
import boto3
from botocore.exceptions import ClientError
from config import region
from config import output_file_path
import pandas as pd
from io import BytesIO

def transform(bucket_name,object_key):
    s3 = boto3.client("s3", region_name=region)
    try:
        # Ensure folder exists
        os.makedirs(os.path.dirname(output_file_path), exist_ok=True)

        response = s3.get_object(Bucket=bucket_name,Key=object_key)
        df = pd.read_csv(BytesIO(response["Body"].read()))

        # Simple transformation
        df = df.dropna()
        grouped_df = (
            df.groupby("species")
              .size()
              .reset_index(name="count")
        )
        # Save transformed file locally
        grouped_df.to_csv(output_file_path, index=False)

        print("Transformed file saved locally:", output_file_path)
        return output_file_path
    
    except Exception as e:
        print("transform error:", e)
        return None

#Upload Transformed file to s3 bucket
def upload_file(bucket_name, output_file_path, object_key2):
    s3 = boto3.client("s3", region_name=region)

    try:
        s3.upload_file(output_file_path, bucket_name, object_key2)
        print("Transformed File uploaded to s3 successfully")

    except ClientError as e:
        print("upload error:", e)