Project Title:
AWS Bedrock Blog Generator

Overview:
This project generates a blog using Amazon Bedrock (LLaMA 3 model) and stores the output in Amazon S3 using AWS Lambda.

Architecture:
User → API Gateway → Lambda → Bedrock → S3

Tech Stack:
AWS Lambda
Amazon Bedrock
Amazon S3
API Gateway
Python (boto3)

Features:
Generates blog from topic input
Uses LLaMA 3 via Bedrock
Stores output in S3
Serverless architecture

How to Run:
Deploy Lambda
Attach IAM role (Bedrock + S3 access)
Create API Gateway
Send POST request:
{
  "blogtopic": "Artificial Intelligence"
}

Learning Outcome
Learned Bedrock Converse API
Built serverless architecture
Integrated multiple AWS services
