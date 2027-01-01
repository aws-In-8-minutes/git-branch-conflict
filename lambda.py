# Function 1: StopEC2Instances — triggered at 5 AM UTC
import boto3

ec2 = boto3.client('ec2', region_name='us-east-1')
instances = ['i-0123456789abcdef0']  # your instance ID

def lambda_handler(event, context):
    ec2.stop_instances(InstanceIds=instances)
    print(f"Stopped: {instances}")   

# Function 2: StartEC2Instances — triggered at 10 AM UTC
import boto3

ec2 = boto3.client('ec2', region_name='us-east-2')
instances = ['i-0123456789abcdef0']

def lambda_handler(event, context):
    ec2.start_instances(InstanceIds=instances)
    print(f"Started: {instances}")   
# third commit
