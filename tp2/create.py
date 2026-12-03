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
ZIP_FILE = f"source_code_{CITY.lower()}.zip"
ZIP_PATH = f"source_code/{ZIP_FILE}"
FUNCTION_NAME = f"EsgiAlM2{USERNAME}Tp2{CITY}"
ROLE_ARN = f"arn:aws:iam::{ACCOUNT_ID}:role/EsgiAlM2Lambda{USERNAME}{CITY}"
TAGS = {**common["tags"], "user": USERNAME}

try:
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": REGION},
    )
    print(f"Bucket {BUCKET_NAME} créé dans {REGION}.")
except s3.exceptions.BucketAlreadyOwnedByYou:
    print(f"Bucket {BUCKET_NAME} existe déjà, on continue.")

tag_set = []
for key, value in TAGS.items():
    tag_set.append({"Key": key, "Value": value})

s3.put_bucket_tagging(
    Bucket=BUCKET_NAME,
    Tagging={"TagSet": tag_set},
)
print(f"Tags appliqués : {TAGS}")

s3.upload_file(ZIP_PATH, BUCKET_NAME, ZIP_FILE)
print(f"Fichier {ZIP_FILE} uploadé sur s3://{BUCKET_NAME}/{ZIP_FILE}")

try:
    lambda_client.create_function(
        FunctionName=FUNCTION_NAME,
        Role=ROLE_ARN,
        Handler=common["handler"],
        Runtime=common["runtime"],
        Timeout=common["timeout"],
        Code={"S3Bucket": BUCKET_NAME, "S3Key": ZIP_FILE},
        Tags=TAGS,
    )
    print(f"Lambda {FUNCTION_NAME} créée.")
except lambda_client.exceptions.ResourceConflictException:
    print(f"Lambda {FUNCTION_NAME} existe déjà, on continue.")