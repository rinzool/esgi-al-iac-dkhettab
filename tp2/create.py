import boto3

REGION = "eu-west-3"
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
iam = session.client("iam")

USERNAME = iam.get_user()["User"]["UserName"]

BUCKET_NAME = f"esgi-paris-al-m2-iac-{USERNAME.lower()}-tp2"
TAGS = {
    "school": "esgi",
    "promotion": "al-m2",
    "user": USERNAME,
}

s3.create_bucket(
    Bucket=BUCKET_NAME,
    CreateBucketConfiguration={"LocationConstraint": REGION},
)
print(f"Bucket {BUCKET_NAME} créé dans {REGION}.")

tag_set = []
for key, value in TAGS.items():
    tag_set.append({"Key": key, "Value": value})

s3.put_bucket_tagging(
    Bucket=BUCKET_NAME,
    Tagging={"TagSet": tag_set},
)
print(f"Tags appliqués : {TAGS}")
