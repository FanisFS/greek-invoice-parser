import os
import boto3

S3_ENDPOINT = os.getenv("S3_ENDPOINT")
S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY")
S3_SECRET_KEY = os.getenv("S3_SECRET_KEY")
S3_BUCKET = os.getenv("S3_BUCKET")

s3 = boto3.client(
    "s3",
    endpoint_url=S3_ENDPOINT,
    aws_access_key_id=S3_ACCESS_KEY,
    aws_secret_access_key=S3_SECRET_KEY,
)


def create_bucket_if_not_exists():
    existing_buckets = s3.list_buckets()["Buckets"]
    bucket_names = [b["Name"] for b in existing_buckets]

    if S3_BUCKET not in bucket_names:
        s3.create_bucket(Bucket=S3_BUCKET)


def upload_file(file_bytes: bytes, key: str):
    s3.put_object(Bucket=S3_BUCKET, Key=key, Body=file_bytes)

def download_file(key: str) -> bytes:
    response = s3.get_object(Bucket=S3_BUCKET, Key=key)
    return response["Body"].read()