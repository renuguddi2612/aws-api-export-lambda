import json
import urllib.request
import boto3
from datetime import datetime

s3 = boto3.client("s3")

BUCKET_NAME = "dummyjson-users-data"
API_URL = "https://dummyjson.com/users"

def lambda_handler(event, context):

    req = urllib.request.Request(
        API_URL,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response = urllib.request.urlopen(req)
    data = json.loads(response.read())

    file_name = f"users_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_name,
        Body=json.dumps(data),
        ContentType="application/json"
    )

    return {
        "statusCode": 200,
        "message": "File uploaded to S3",
        "file": file_name
    }