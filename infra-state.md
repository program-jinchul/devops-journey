# Infra State

마지막 갱신: 2026-12-21

## AWS 계정
- 리전: ap-northeast-2 (서울)
- CLI 프로필
  - default: 작업용 (IAM 사용자 jinchul-dev, 쓰기 권한)
  - claude-readonly: IAM 사용자 claude-readonly, 정책 ViewOnlyAccess + AWSBillingReadOnlyAccess. 진단 CLI와 Claude 조회 작업용
- 플랜: 유료 플랜(2026-11 전환), Organizations 미가입
- 크레딧: AWS Summit 크레딧 사용 중, 2027-05-20 만료
- 비용 알림: 매일 21시 비용 알림 수신 중

## 현재 떠 있는 리소스
- 과금 리소스 없음. 과금 리소스가 남아 있으면 일일 비용 알림에 잡힘
- 남은 비과금 리소스 (2026-11-11 기준): S3 버킷 jinchul-devops-bucket, CloudWatch 로그 그룹 access.log

## 레포 (program-jinchul/devops-journey)
- 위치: WSL ~/dev/devops-journey
- 폴더: python/, bash/, aws/, terraform/, TIL/, .claude/
- 태그 broken-baseline (73b20e9): Terraform EC2에 접속할 수 없는 상태를 기준점으로 남김. 진단 CLI의 FAIL 테스트용
- 시크릿: .env, terraform.tfvars 모두 gitignore 처리
- Claude Code 규칙은 레포 루트의 CLAUDE.md

## Terraform
- 구조: 루트 + modules/vpc, modules/ec2
- 리소스: VPC, Subnet 1개(public), IGW, Route Table, SG, EC2
- state: 로컬 (원격 state는 3학년 이후). tfstate는 커밋 금지
- SG: 22번은 내 IP로 제한(terraform.tfvars의 my_ip_cidr, 장소가 바뀌면 갱신), 80번은 0.0.0.0/0
- AMI: data source로 최신 Ubuntu 24.04 amd64 조회 (most_recent라 새 빌드가 나오면 plan에서 인스턴스 교체가 뜰 수 있음)
- 알려진 문제 (블로커, 1주차에 수정 중, 데드라인 12/27): 퍼블릭 IP 설정 없음, key_name 없음, user_data 없음, 루트 outputs.tf 비어 있음(terraform_boto3.py가 루트 instance_id 출력에 의존)

## Python 스크립트 상태
- rds_monitor.py: start/stop 둘 다 주석 처리 (실행하면 조회만 함)
- aws_manager.py: start/stop/upload/delete를 명시적으로 분기, 그 외 입력은 안내 메시지만 출력
- 리소스 ID 하드코딩: EC2 i-0e36eada750cf6cab(삭제됨), RDS jinchul-db(삭제됨), S3 jinchul-devops-bucket