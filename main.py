
from config import *
from create_s3 import create_bucket
from upload_s3 import upload_file
from upload_s3 import transform
from delete_s3 import delete_file


def main():
    create_bucket(create_bucket_name)
    upload_file(upload_bucket_name, output_file_path, object_key2)
    delete_file(upload_bucket_name, object_key, object_key2)
    

if __name__ == "__main__":
    main()