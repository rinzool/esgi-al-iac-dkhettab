import boto3

REGION = "eu-west-3"
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
USERNAME = "dkhettab"

BUCKET_NAME = f"esgi-paris-al-m2-iac-{USERNAME}-tp2"
ZIP_FILE = "source_code_paris.zip"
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
