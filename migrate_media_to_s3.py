import boto3
import os
import mimetypes
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("AWS_ENDPOINT_URL"),
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
)

BUCKET = os.getenv("AWS_STORAGE_BUCKET_NAME")
BASE_DIR = "media"

for root, _, files in os.walk(BASE_DIR):
    for name in files:
        path = os.path.join(root, name)
        key = path.replace("\\", "/")

        with open(path, "rb") as f:
            s3.put_object(
                Bucket=BUCKET,
                Key=key,
                Body=f,
                ContentType=mimetypes.guess_type(path)[0] or "application/octet-stream",
                ChecksumSHA256=''
            )

        print("OK", key)
