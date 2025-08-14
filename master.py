import datetime
import time
import boto3
import os 

# secret key: iPu9l/oZ2cETC0e71ahv2i5D9/uHRVEgc4J/rgO/
db=boto3.resource('dynamodb')
table=db.Table("employees")
table.put_item(
    Item={
        'emp_id':'2',
        'name':'Harsha'
    }
)