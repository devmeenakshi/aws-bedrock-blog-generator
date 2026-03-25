import boto3
import json
import botocore.config
from datetime import datetime


def blog_generate_using_bedrock(blogtopic: str) -> str:
    try:
        bedrock = boto3.client(
            "bedrock-runtime",
            region_name="us-east-1",
            config=botocore.config.Config(
                read_timeout=300,
                retries={"max_attempts": 3}
            )
        )

        prompt = f"Write a 250-word blog on the topic: {blogtopic}"

        response = bedrock.converse(
            modelId="meta.llama3-8b-instruct-v1:0",
            messages=[
                {
                    "role": "user",
                    "content": [{"text": prompt}]
                }
            ],
            inferenceConfig={
                "maxTokens": 512,
                "temperature": 0.5,
                "topP": 0.9
            }
        )

        return response["output"]["message"]["content"][0]["text"]

    except Exception as e:
        print(f"Error Generating the blog: {e}")
        return ""


def save_blog_details_s3(s3_key, s3_bucket, generate_blog):
    s3 = boto3.client('s3')

    try:
        s3.put_object(
            Bucket=s3_bucket,
            Key=s3_key,
            Body=generate_blog
        )
        print("Code saved to S3")

    except Exception as e:
        print(f"Error saving to S3: {e}")


def lambda_handler(event, context):

    # Handle both API Gateway and direct invocation
    if 'body' in event:
        body = json.loads(event['body'])
    else:
        body = event

    blogtopic = body.get('blogtopic', 'AI')

    generate_blog = blog_generate_using_bedrock(blogtopic)

    if generate_blog:
        current_time = datetime.now().strftime('%H%M%S')
        s3_key = f"blog-output/{current_time}.txt"
        s3_bucket = 'aws-bedrock-demo-bucket'  # ✅ valid name

        save_blog_details_s3(s3_key, s3_bucket, generate_blog)

    else:
        print("No Blog is Generated")

    return {
        'statusCode': 200,
        'body': json.dumps('Blog Generation Completed')
    }