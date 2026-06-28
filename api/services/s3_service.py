import boto3
import os
import uuid

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
S3_BUCKET = os.getenv("AWS_S3_BUCKET", "resume-bucket")

def get_presigned_upload_url(filename: str, content_type: str) -> dict:
    s3 = boto3.client("s3", region_name=AWS_REGION)
    key = f"resumes/{uuid.uuid4()}/{filename}"
    url = s3.generate_presigned_url(
        "put_object",
        Params={"Bucket": S3_BUCKET, "Key": key, "ContentType": content_type},
        ExpiresIn=300,
    )
    return {"upload_url": url, "s3_key": key, "expires_in": 300}
