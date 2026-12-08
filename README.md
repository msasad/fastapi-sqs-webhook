# FastAPI SQS Webhook

A minimal API that accepts a JSON request body and sends it to an Amazon SQS queue.

## Setup

Requires Python 3.10+ and AWS credentials available through boto3's standard credential chain. The AWS identity needs `sqs:SendMessage` permission on the target queue.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export SQS_QUEUE_URL="https://sqs.<region>.amazonaws.com/<account-id>/<queue-name>"
# Optional; otherwise boto3 uses its normal region configuration.
export AWS_DEFAULT_REGION="<region>"
uvicorn app:app --reload
```

## Send a message

```bash
curl -X POST http://localhost:8000/messages \
  -H 'Content-Type: application/json' \
  -d '{"event":"created","id":123}'
```

A successful request returns HTTP `202` with the SQS message ID. The endpoint returns `503` if `SQS_QUEUE_URL` is unset and `502` if SQS rejects the message.
