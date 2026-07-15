import boto3
from botocore.exceptions import NoCredentialsError
import os

# This script demonstrates a basic file upload to AWS S3.
# It's a foundational step for anyone starting with AWS.

# --- Configuration ---
# Ensure you have AWS credentials configured (e.g., via environment variables, ~/.aws/credentials, or IAM role).
# Replace 'your-unique-bucket-name' with a globally unique S3 bucket name.
# Replace 'example_file.txt' with the name of the file you want to upload.
# Replace 'path/to/your/local/file.txt' with the actual path to your local file.

BUCKET_NAME = os.environ.get('AWS_S3_BUCKET_NAME', 'your-unique-bucket-name')
LOCAL_FILE_PATH = os.environ.get('LOCAL_FILE_PATH', 'example_file.txt')
S3_FILE_KEY = os.environ.get('S3_FILE_KEY', 'uploads/example_file.txt')

def create_dummy_file(filename):
    """Creates a dummy file for demonstration purposes."""
    try:
        with open(filename, 'w') as f:
            f.write("This is a test file for AWS S3 upload.\n")
            f.write("Hello from the zero-day roadmap!\n")
        print(f"Created dummy file: {filename}")
    except IOError as e:
        print(f"Error creating dummy file {filename}: {e}")
        exit(1)

def upload_to_s3(file_path, bucket, s3_key):
    """Uploads a file to an S3 bucket."""
    # Initialize the S3 client
    s3_client = boto3.client('s3')

    try:
        # Upload the file
        s3_client.upload_file(file_path, bucket, s3_key)
        print(f"File '{file_path}' uploaded successfully to '{bucket}/{s3_key}'")
    except FileNotFoundError:
        print(f"The file '{file_path}' was not found.")
    except NoCredentialsError:
        print("AWS credentials not found. Please configure your credentials.")
    except Exception as e:
        print(f"An error occurred during upload: {e}")

if __name__ == "__main__":
    # Create a dummy file if it doesn't exist
    if not os.path.exists(LOCAL_FILE_PATH):
        create_dummy_file(LOCAL_FILE_PATH)

    # Check if bucket name is set to default placeholder
    if BUCKET_NAME == 'your-unique-bucket-name':
        print("Please set the AWS_S3_BUCKET_NAME environment variable or update BUCKET_NAME in the script.")
        print("Bucket names must be globally unique.")
    else:
        # Perform the upload
        upload_to_s3(LOCAL_FILE_PATH, BUCKET_NAME, S3_FILE_KEY)

    # Clean up the dummy file (optional)
    # if os.path.exists(LOCAL_FILE_PATH) and LOCAL_FILE_PATH == 'example_file.txt':
    #     os.remove(LOCAL_FILE_PATH)
    #     print(f"Removed dummy file: {LOCAL_FILE_PATH}")
