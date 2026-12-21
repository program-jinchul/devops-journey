# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal DevOps learning log (Korean-language), not a deployable application. It mixes standalone practice scripts, Terraform IaC, and markdown notes. There is no build system, test suite, linter config, or dependency manifest. Write docs and comments in Korean to match the existing content. TIL entries are written in English from 2026-12-21 (daily, ~10 sentences); older Korean TIL files stay as they are.

- `python/` — standalone boto3/psutil/requests scripts, each run directly (`python python/<script>.py`). Some act on **real AWS resources** (start/stop EC2 and RDS, S3 upload/delete). Don't execute them to "test" a change without the user's OK. `rds_monitor.py` has its start/stop calls commented out (describe only). `aws_manager.py` branches explicitly on start/stop/upload/delete and only prints a message for other input. The EC2/RDS IDs hardcoded in them point to deleted resources, so those scripts can't run as-is.
- `bash/` — small shell practice scripts.
- `terraform/` — root module that calls `modules/vpc` and `modules/ec2`.
- `aws/` — per-service notes (VPC, EC2, RDS, S3, IAM, CloudWatch).
- `TIL/` — daily notes. New files from 2026-11-08: `YYYY-MM-DD_topic.md` (topic: lowercase English, underscores). Older files keep `YYYY-MM-DD.md` / `YYYY-MM-DD~DD.md`; don't rename them.
- `.claude/` — `hooks/guard_bash.sh` (PreToolUse guard that blocks risky Bash), `agents/aws-auditor.md` (read-only cost/resource audit), `skills/til_writer/` (TIL drafts).

## Current AWS state

EC2 `i-0e36eada750cf6cab` and RDS `jinchul-db` are deleted. No billable resources remain.

Remaining (not billable, as of 2026-11-11):
- S3 bucket `jinchul-devops-bucket`
- CloudWatch log group `access.log`

The AWS write profile is `default` (IAM user `jinchul-dev`). There is no profile named `jinchul-dev`.

## Commands

Run scripts from the repo root. Paths like `python/test.txt` and `cwd="terraform"` in the scripts assume that.

```bash
# Terraform (from terraform/)
terraform init
terraform fmt -recursive
terraform validate
terraform plan
terraform apply      # creates real AWS resources — confirm with the user first
terraform output instance_id

# Python (no requirements file; deps used: boto3, psutil, requests, python-dotenv)
python python/terraform_boto3.py
```

`github_grass.py` reads `GITHUB_TOKEN` from a `.env` file at the repo root. `.env`, `.terraform/`, and tfstate files are gitignored. `.terraform.lock.hcl` is committed and includes linux_amd64 hashes.

## Architecture notes

- **Region:** everything is hardcoded to `ap-northeast-2` (Seoul), both the Terraform provider and every boto3 client.
- **Terraform data flow:** root `main.tf` passes `module.vpc.vpc_id` / `module.vpc.subnet_id` into the `ec2` module. The VPC module builds a single public subnet with an IGW, a route table, and an association. The EC2 module owns its security group (22 restricted to `ssh_allowed_cidr`, passed from root `my_ip_cidr` in the gitignored `terraform.tfvars`; ... 80 open to 0.0.0.0/0) and an AMI looked up by `data.aws_ami.ubuntu` (latest Canonical Ubuntu 24.04 amd64 build; a new build can make plan replace the instance). Modules don't declare their own `terraform`/`provider` blocks. A module variable without a `default` is required and must be passed from the root.
- **Terraform → Python link:** `python/terraform_boto3.py` shells out to `terraform output instance_id` in `terraform/` and then queries that instance with boto3. That only works if the **root** module exposes `instance_id`. Right now `terraform/outputs.tf` is empty, and only `modules/ec2/outputs.tf` defines it. To fix this, re-export it at the root (`value = module.ec2.instance_id`).
- `terraform/variables.tf` declares only `my_ip_cidr` (value in the gitignored `terraform.tfvars`). `main.tf` passes literals into the modules.
- **Hardcoded resource identifiers** across the Python scripts: EC2 `i-0e36eada750cf6cab` (deleted), RDS `jinchul-db` (deleted), S3 bucket `jinchul-devops-bucket`.
- **Name tags:** `jinchul-<resource>` with no `-tf` suffix (e.g. `jinchul-vpc`).
- `python/system_monitor.py` and `bash/system_monitor.sh` assume Windows/WSL disk paths (`C:\\`, `/mnt/c`).

## 규칙
- 커밋 컨벤션: feat / docs / refactor / chore / fix
- 파일·폴더명: 영문_언더바
- 시크릿은 .env에만, 절대 커밋 금지 (.gitignore 확인)
- AWS 리전: ap-northeast-2

- 안티 오버엔지니어링: 요청된 범위만 구현. 새 추상화·설정·파일은 필요가 확인될 때만 추가
- 의존성: 표준 라이브러리 우선. 새 패키지·Terraform 모듈·provider는 추가 전에 이유를 말하고 확인받을 것
- 새로 만들기 전에 기존 코드·모듈 재사용부터 검토

## AWS 권한
- 기본 프로필은 claude-readonly (조회 전용)
- default 프로필(IAM 사용자 jinchul-dev, 쓰기 권한)은 내가 명시적으로 요청할 때만 사용
- terraform apply / destroy, 리소스 생성·삭제는 Claude가 실행하지 않는다
- python/ 스크립트는 실제 AWS 리소스를 건드리므로 내 승인 없이 실행 금지

## 작업 방식
- 코드·문서 수정은 내가 직접 한다. 파일 수정은 내가 요청할 때만. 기본은 방향을 먼저 주고, 내가 막히면 힌트
- 요구사항이 모호하면 코드 작성 전에 질문
- 터미널 작업은 명령어 하나씩, 결과 확인 후 다음 단계
- 문제가 생기면 고치기 전에 증거부터: 상태·로그 확인 → 원인 → 조치
- Terraform은 plan까지만 실행. apply / destroy는 내가 실행
- 커밋 메시지는 대신 쓰지 않는다. 내가 쓴 걸 검토만 (prefix: 명령형 소문자, 50자 이내)
- push는 내가 실행
- 진단 CLI부터는 feature 브랜치 → PR로 작업
- 완료 처리 전에 검증 명령어와 결과 제시
