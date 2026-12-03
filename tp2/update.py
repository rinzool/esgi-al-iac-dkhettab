import json
import sys

import boto3

with open("config/common.json") as f:
    common = json.load(f)

with open(sys.argv[1]) as f:
    config = json.load(f)

REGION = config["region"]
CITY = config["city"]
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
lambda_client = session.client("lambda")
USERNAME = common["username"]
ACCOUNT_ID = common["account_id"]

BUCKET_NAME = f"esgi-{CITY.lower()}-al-m2-iac-{USERNAME.lower()}-tp2"
FUNCTION_NAME = f"EsgiAlM2{USERNAME}Tp2{CITY}"
ROLE_ARN = f"arn:aws:iam::{ACCOUNT_ID}:role/EsgiAlM2Lambda{USERNAME}{CITY}"
TAGS = {**common["tags"], "user": USERNAME}

tag_set = []
for key, value in TAGS.items():
    tag_set.append({"Key": key, "Value": value})

s3.put_bucket_tagging(
    Bucket=BUCKET_NAME,
    Tagging={"TagSet": tag_set},
)
print(f"Tags du bucket {BUCKET_NAME} mis à jour : {TAGS}")

response = lambda_client.update_function_configuration(
    FunctionName=FUNCTION_NAME,
    Role=ROLE_ARN,
    Handler=common["handler"],
    Runtime=common["runtime"],
    Timeout=common["timeout"],
)
print(f"Lambda {FUNCTION_NAME} mise à jour : runtime {common['runtime']}, timeout {common['timeout']}s")

lambda_client.tag_resource(
    Resource=response["FunctionArn"],
    Tags=TAGS,
)
print(f"Tags de la Lambda {FUNCTION_NAME} mis à jour : {TAGS}")