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
- 과금 리소스 없음 (2026-12-21 Terraform destroy 후 aws-auditor로 확인). 과금 리소스가 남아 있으면 일일 비용 알림에 잡힘
- 남은 비과금 리소스 (2026-11-11 기준): S3 버킷 jinchul-devops-bucket, CloudWatch 로그 그룹 access.log

## 레포 (program-jinchul/devops-journey)
- 위치: WSL ~/dev/devops-journey
- 폴더: python/, bash/, aws/, terraform/, TIL/, postmortems/, .claude/
- 태그 broken-baseline (73b20e9): Terraform EC2에 접속할 수 없는 상태를 기준점으로 남김. 진단 CLI의 FAIL 테스트용
- 태그 fixed-baseline (aac5e68): 12/21 수정본. apply → curl로 Nginx 응답 확인됨. 진단 CLI의 PASS 테스트용
- 시크릿: .env, terraform.tfvars 모두 gitignore 처리
- Claude Code 규칙은 레포 루트의 CLAUDE.md

## Terraform
- 구조: 루트 + modules/vpc, modules/ec2
- 리소스: VPC, Subnet 1개(public), IGW, Route Table, SG, EC2, Key Pair
- state: 로컬 (원격 state는 3학년 이후). tfstate는 커밋 금지
- SG: 22번은 내 IP로 제한(terraform.tfvars의 my_ip_cidr, 장소가 바뀌면 갱신), 80번은 0.0.0.0/0
- AMI: data source로 최신 Ubuntu 24.04 amd64 조회 (most_recent라 새 빌드가 나오면 plan에서 인스턴스 교체가 뜰 수 있음)
- EC2: 퍼블릭 IP 할당, user_data로 Nginx 설치
- Key Pair: jinchul-web-key (ssh-keygen으로 만든 공개키를 aws_key_pair로 등록, 개인키는 로컬 보관)
- 루트 outputs: instance_id, public_ip (terraform_boto3.py의 instance_id 의존 해결)
- 정리 (12/21): 안 쓰는 루트 변수 제거, Name 태그 통일

## Python 스크립트 상태
- rds_monitor.py: start/stop 둘 다 주석 처리 (실행하면 조회만 함)
- aws_manager.py: start/stop/upload/delete를 명시적으로 분기, 그 외 입력은 안내 메시지만 출력
- 리소스 ID 하드코딩: EC2 i-0e36eada750cf6cab(삭제됨), RDS jinchul-db(삭제됨), S3 jinchul-devops-bucket