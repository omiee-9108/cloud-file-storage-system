from flask import Flask, request, jsonify
import mysql.connector
import boto3
from config import *

app = Flask(__name__)

# Database Connection
db = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = db.cursor()

# S3 Client
s3 = boto3.client('s3', region_name=AWS_REGION)

@app.route('/')
def home():
    return "Cloud File Storage System Running"

# Upload File
@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    filename = file.filename

    # Upload to S3
    s3.upload_fileobj(file, AWS_BUCKET_NAME, filename)

    file_url = f"https://{AWS_BUCKET_NAME}.s3.{AWS_REGION}.amazonaws.com/{filename}"

    # Save metadata to database
    sql = "INSERT INTO files (filename, s3_url) VALUES (%s, %s)"
    cursor.execute(sql, (filename, file_url))
    db.commit()

    return jsonify({"message": "File uploaded successfully", "url": file_url})

# List Files
@app.route('/files', methods=['GET'])
def list_files():
    cursor.execute("SELECT filename, s3_url, upload_time FROM files")
    files = cursor.fetchall()

    data = []
    for f in files:
        data.append({
            "filename": f[0],
            "url": f[1],
            "uploaded": str(f[2])
        })

    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
