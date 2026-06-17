import boto3
from botocore.exceptions import ClientError
from config import region


def delete_file(bucket_name, object_key, object_key2):
    s3 = boto3.client("s3", region_name=region)

    try:
        s3.delete_objects(Bucket=bucket_name,
                          Delete={ "Objects": [
                    {"Key": object_key},
                    {"Key": object_key2}
                ]})
        print("File deleted successfully")

    except ClientError as e:
        print("delete error:", e)