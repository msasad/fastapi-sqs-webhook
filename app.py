import json
import os
from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError
from fastapi import Body, FastAPI, HTTPException

app = FastAPI(title="FastAPI SQS Webhook")
sqs = boto3.client("sqs")


@app.post("/messages", status_code=202)
def send_message(payload: Any = Body(...)) -> dict[str, str]:
    """Send the incoming JSON payload to the configured SQS queue."""
    queue_url = os.getenv("SQS_QUEUE_URL")
    if not queue_url:
        raise HTTPException(status_code=503, detail="SQS_QUEUE_URL is not configured")

    try:
        result = sqs.send_message(
            QueueUrl=queue_url,
            MessageBody=json.dumps(payload),
        )
    except (BotoCoreError, ClientError) as exc:
        raise HTTPException(status_code=502, detail="Could not send message to SQS") from exc

    return {"messageId": result["MessageId"]}
