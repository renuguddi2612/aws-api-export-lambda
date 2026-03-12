import json
import urllib.request
import boto3
import csv
import io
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

    users = data["users"]

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    json_file = f"users_{timestamp}.json"
    csv_file = f"users_{timestamp}.csv"

    # Upload JSON
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=json_file,
        Body=json.dumps(data),
        ContentType="application/json"
    )

    # Convert JSON to CSV
    csv_buffer = io.StringIO()

    fieldnames = users[0].keys()
    writer = csv.DictWriter(csv_buffer, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(users)

    # Upload CSV
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=csv_file,
        Body=csv_buffer.getvalue(),
        ContentType="text/csv"
    )

    return {
        "statusCode": 200,
        "message": "JSON and CSV uploaded",
        "json_file": json_file,
        "csv_file": csv_file
    }