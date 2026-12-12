"""
현재 입력되어있는 ec2,rds의 instance id는 유지하고 있지 않다.
"""
import boto3 # aws를 코드로 제어할 수 있게 해주는 라이브러리

class AwsManager: # AWSManager 객체를 만들어 각각의 aws 기능들을 제어
    def __init__(self, region='ap-northeast-2'): # 변수들 초기화
        self.ec2 = boto3.client('ec2', region_name='ap-northeast-2')
        self.rds = boto3.client('rds', region_name='ap-northeast-2')
        self.s3 = boto3.client('s3', region_name='ap-northeast-2')

    def ec2_monitor(self, action): # ec2 관리
        # EC2 monitor
        if action == 'start':
            print('EC2를 실행합니다.')
            self.ec2.start_instances(InstanceIds=['i-0e36eada750cf6cab'])
        elif action == "stop":
            print('EC2를 중지합니다.')
            self.ec2.stop_instances(InstanceIds=['i-0e36eada750cf6cab'])
        else:
            print("제대로 입력하세요.")

    def rds_monitor(self, action): # rds 관리
        # RDS monitor
        if action == 'start':
            print('RDS를 시작합니다.')
            self.rds.start_db_instance(DBInstanceIdentifier='jinchul-db')
        elif action == "stop":
            print('RDS를 중지합니다.')
            self.rds.stop_db_instance(DBInstanceIdentifier='jinchul-db')
        else:
            print("제대로 입력하세요.")

    def s3_monitor(self, action): # s3 관리
        # S3 monitor
        if action == "upload":
            print('버킷을 조회합니다.')
            self.s3.upload_file('python/test.txt', 'jinchul-devops-bucket', 'test.txt')
        elif action == "delete":
            print('버킷을 삭제합니다.')
            self.s3.delete_object(
    Bucket = 'jinchul-devops-bucket',
    Key = 'test.txt'
)
        else:
            print("제대로 입력하세요.")


manager = AwsManager()

service = input("ec2 / rds / s3: ")
action = input("start / stop / upload / delete: ")

if service == "ec2":
    manager.ec2_monitor(action)
elif service == "rds":
    manager.rds_monitor(action)
elif service == "s3":
    manager.s3_monitor(action)