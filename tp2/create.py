import json
import sys

import boto3

with open(sys.argv[1]) as f:
    config = json.load(f)

REGION = config["region"]
CITY = config["city"]
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
lambda_client = session.client("lambda")
USERNAME = "DKhettab"

BUCKET_NAME = f"esgi-{CITY.lower()}-al-m2-iac-{USERNAME.lower()}-tp2"
ZIP_FILE = f"source_code_{CITY.lower()}.zip"
ZIP_PATH = f"source_code/{ZIP_FILE}"
TAGS = {
    "school": "esgi",
    "promotion": "al-m2",
    "user": USERNAME,
}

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
        FunctionName=f"EsgiAlM2{USERNAME}Tp2{CITY}",
        Role=f"arn:aws:iam::815270442346:role/EsgiAlM2Lambda{USERNAME}{CITY}",
        Handler="lambda_function.lambda_handler",
        Runtime="python3.13",
        Code={"S3Bucket": BUCKET_NAME, "S3Key": ZIP_FILE},
        Tags=TAGS,
    )
    print("Lambda créée.")
except lambda_client.exceptions.ResourceConflictException:
    print("Lambda existe déjà, on continue.")