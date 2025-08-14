import boto3
import os
import datetime
import pandas as pd
import matplotlib.pyplot as plt

#  creating a bucker s3 
s3_client=boto3.client('s3')

BUCKET_NAME='saimukeshreddyvanchas3'
FILEPATH='professsional.jpeg'
OBJECTNAME='images/professional.jpeg'

s3_client.upload_file(FILEPATH,BUCKET_NAME,OBJECTNAME)
print(f"✅ File '{FILEPATH}' uploaded to 's3://{BUCKET_NAME}/{OBJECTNAME}' successfully.")