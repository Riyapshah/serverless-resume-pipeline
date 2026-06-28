"""
AWS Lambda: S3 Event Trigger — triggered when a resume is uploaded to S3.
Validates the file and sends a message to kick off ETL extraction.
"""
import json
import boto3
import os
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client("s3")
lambda_client = boto3.client("lambda")

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}
EXTRACTION_FUNCTION = os.environ.get("EXTRACTION_FUNCTION_ARN", "")


def handler(event, context):
    """S3 PUT event handler."""
    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]
        size = record["s3"]["object"]["size"]

        ext = "." + key.rsplit(".", 1)[-1].lower() if "." in key else ""
        if ext not in ALLOWED_EXTENSIONS:
            logger.warning(f"Skipping unsupported file: {key}")
            continue

        logger.info(f"Processing resume: s3://{bucket}/{key} ({size} bytes)")

        payload = {
            "bucket": bucket,
            "key": key,
            "size": size,
            "source": "s3_trigger",
        }

        if EXTRACTION_FUNCTION:
            lambda_client.invoke(
                FunctionName=EXTRACTION_FUNCTION,
                InvocationType="Event",  # async
                Payload=json.dumps(payload),
            )
        else:
            logger.info(f"No extraction function configured. Payload: {payload}")

    return {"statusCode": 200, "body": "Ingestion complete"}
