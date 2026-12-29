# DevOps Journey Roadmap

## 목표 (겨울방학 2026-12-21 ~ 2027-02-28)
- AWS SAA 취득
- 포트폴리오: EC2 접속 불가 진단 CLI 완성
- 영어: 한국어로 떠오른 생각을 영어로 바로 꺼내기 (DevOps 영어 TIL 중심)
- 토익: 아주 가볍게 감 유지 (졸업요건 600점, 졸업 전까지)

## 완료한 것
- [x] 레포 정리 (2026-11-17): README 과장 수정, 위험 스크립트 안전조치, broken-baseline 태그
- [x] 프로젝트 세팅 (2026-12-12): 지침, roadmap, infra-state, CLAUDE.md 갱신, Issues 4개, TIL 템플릿
- [x] Terraform 수정 (2026-12-21): 퍼블릭 IP, key_name, user_data(Nginx), 루트 outputs, 안 쓰는 변수·Name 태그 정리. apply → curl → destroy 검증, 포스트모템(postmortems/)

## 일정
| 주차 | 기간 | 내용 |
|---|---|---|
| 0 | 12/18~20 → 12/21 완료 | Terraform 수정, Claude Code UI 수정(완료) |
| 1~2 | 12/21~1/2 | SAA 강의·실습 |
| 3 | 1/3~13 | 여행. Anki(영어 + SAA, 하루 15분)와 retell |
| 4~5 | 1/14~24 | SAA + 모의고사 |
| 6 | 1/25~31 | SAA 응시 (1월 초에 미리 예약, 일정 변경 가능 기한 확인) |
| 7~9 | 2/1~21 | 진단 CLI + GitHub Actions CI, 코테 하루 1문제 |
| 10 | 2/22~28 | TODO 정리, README·구성도, 방학 회고 |

연휴(12/24~25, 12/31~1/1)는 평소대로 진행한다.

밀리면 10주차 버퍼부터 쓴다. SAA 응시가 1주 밀리면 진단 CLI·CI는 2/8~28로 이동하고, TODO 정리(Issues)와 README 구성도는 3학년 1학기로 넘긴다. README 본문(무엇/왜/결과, 사용법)과 방학 회고는 유지한다.
버퍼가 부족하면 코테를 가장 먼저 멈춘다.

## 단계별 범위와 완료 기준

### 0주차: Terraform 수정
- 범위: 퍼블릭 IP, key_name, user_data(Nginx), 루트 outputs, 안 쓰는 변수 정리
- 원칙: curl이 실패하면 코드부터 고치지 말고 실패 유형을 먼저 확인 (timeout / connection refused)
- 완료 기준: apply → `curl <public_ip>`에서 Nginx 응답 확인 → destroy, 포스트모템 1개(영어)

### 1~6주차: SAA
- 완료 기준: 모의고사 80% 이상 2회 연속 달성 후 응시, 합격 (합격선 720/1000)
- 5주차까지 80%가 안 나오면 응시를 1주 미루고 10주차 버퍼를 쓴다
- 공부한 개념은 영어 TIL로 쓰고, 장애·blast radius 질문에 답해보기

### 7~9주차: 진단 CLI
- 점검 순서: 인스턴스 상태 → 퍼블릭 IP → 라우트 테이블 IGW → NACL → SG 인바운드, 단계별 PASS/FAIL
- OS 내부(sshd, nginx 프로세스 등)는 범위 밖. README에 명시
- 범위: argparse + 표준 라이브러리 + boto3(읽기 전용, claude-readonly 프로필) + 테스트 + README 구성도. 여기까지만
- exit code: 전부 PASS면 0, 하나라도 FAIL이면 1. API 호출에 timeout
- 작업 방식: feature 브랜치 → PR → 셀프 리뷰 → merge. 시작할 때 main에 branch protection
- 완료 기준: broken-baseline 상태에서 FAIL, 수정본에서 PASS 확인, 테스트 통과, 포스트모템 1개(영어)

### 7~9주차: 코테 (Python)
- 하루 1문제, 30~45분. 프로그래머스 Lv1부터 시작, Lv2를 막힘없이 풀면 백준 실버로
- 완료 기준: 2/21까지 Lv2 문제를 도움 없이 풀 수 있는 상태
- 막힌 자료구조는 python-ds 레포에서 직접 구현
- 일정이 밀리면 코테를 먼저 멈춘다 (CLI 우선)

### 10주차: 마무리
- Issues 처리, README를 "무엇을 / 왜 / 결과" 형식으로 정리, 구성도, 방학 회고

## 영어 루틴
- 매일: 영어 TIL 10문장(TIL/), 1분 retell, Anki
- 주 2~3회: 역번역, 쉐도잉, 토익(가볍게)
- 주 1회: 오류 패턴 정리 (09 English)
- 녹음: 1·5·10주차, DevOps 개념 하나를 대본 없이 2분 영어로 설명

## TODO
GitHub Issues로 관리 (4개 등록됨, 2026-12-12)

## 3학년 이후
- K8s/EKS (스토리지구조 수업 minikube·PVC 실습에서 이어서), Terraform 원격 state, Prometheus/Grafana, Docker 심화
- Java 수업(3학년): 나중에 Java 앱을 Docker·CI/CD 실습 대상으로 활용
- 코테: 학기 중 하루 1문제 루틴 유지

## 진행 기록
| 날짜 | 한 것 | 막힌 것 | 다음 |
|---|---|---|---|

| 2026-12-12 | 프로젝트 세팅 완료 (지침, roadmap, infra-state, CLAUDE.md, Issues, TIL 템플릿) | - | 0주차 Terraform 수정 (12/18~) |

| 2026-12-21 | Terraform 수정 완료, apply→curl→destroy 검증, 포스트모템(postmortems/) | 참조에 따옴표 붙이는 실수 2회, 커밋 없는 상태에서 --amend로 이전 커밋 덮어씀 → reflog + reset --soft로 복구(push 전) | SAA 강의 시작 (비고: 0주차 미착수 → 1주차 병행, 당일 완료, SAA 일정 영향 없음) |

| 2026-12-23 | SAA 1일차: ELB·ASG·RDS(Multi-AZ/Read Replica)·SQS 개념·문제, ALB+ASG 자가 복구 실습(헬스체크 타입 EC2 → ELB 수정 재현), 리소스 정리 | - | SAA 2일차, 교재 구매 |

| 2026-12-24 | SAA 2일차: 디커플링(SQS·SNS·팬아웃), Route 53, DR·백업 개념·문제, D2 핵심 범위 1회독. SNS→SQS 팬아웃 CLI 실습(큐 접근 정책 누락 재현→수정), 리소스 정리 | - | SAA 3일차, Udemy 강의 결제 |

| 2026-12-25 | SAA 3일차: D4 비용 최적화 1회독, D3 Part 1 스토리지 9.5/10, Part 2 캐싱 7/10. 실습: CloudFront stale 캐시 재현→Invalidation으로 복구, 파일명 버전으로 재발 방지 검증. TIL, 포스트모템 | 캐싱 10번 힌트. 재출제: Write-Through vs Lazy Loading, DAX와 strongly consistent read, Instance Store 데이터 소실 이유 | D3 Part 3(DB·컴퓨팅 선택, Kinesis·분석) | 실습: CloudFront stale 캐시 재현→Invalidation으로 복구, 파일명 버전으로 재발 방지 검증. TIL, 포스트모템

| 2026-12-26 | SAA 4일차: D3 Part 3(DB·컴퓨팅 선택, Kinesis·분석) 10/10, D1 Secure 1차 3/10 → 개념 정리 후 2차 6.5/10. 실습: 버킷 정책 명시적 Deny로 AccessDenied 재현→원인 확인→정책 제거로 복구(CLI). TIL, 포스트모템 | D1 2번(SCP 몰라서 못 풂), 10번(절반). 재출제: SCP, CloudTrail vs VPC Flow Logs, Identity Center vs Cognito, AccessDenied vs timeout 구분 | D1 약점 재확인, 누적 오답 섞어서 재출제 |

| 2026-12-27 | SAA 5일차: 누적 오답 재출제 7.5/10, 서버리스(API Gateway·EventBridge·Step Functions) 9/10, 컨테이너(ECS·EKS·Fargate) 8/10 | 재출제: Lazy Loading vs Write-Through, GuardDuty/Macie/WAF, ASG 로그 보관, WebSocket API, 오래 걸리는 작업 비동기 처리, 헬스 체크 유예 시간, Fargate vs EC2 방식 | 마이그레이션(DMS, SCT) → 관리(CloudFormation, Control Tower) → D1 10문항 → 모의고사 1회 |

| 2026-12-28 | SAA 6일차: 마이그레이션(DMS·SCT)+관리(CloudFormation·Control Tower) 7/10, D1 Secure 3차 8/10. 실습: Terraform drift 재현(CLI로 443 수동 추가→apply 때 삭제돼 장애 재발)→코드에 반영, plan "No changes" 확인. TIL, 포스트모템 | D1 6·10번 몰라서 못 풂. 재출제: DMS vs SCT, drift, SCP(예방) vs Config(탐지), Shield Standard/Advanced, kms:Decrypt, CloudTrail vs Config | 모의고사 1회 → 약점 확인 → 응시일 판단 |

| 2026-12-29 | SAA 7일차: VPC 점검 4/5, 보충 묶음(S3 성능·이벤트, DynamoDB 인덱스·Streams·TTL, 엣지 함수, MQ, Directory Service, AI/ML) 8/10, 개념정리 노트 20~23장 추가(52쪽) | 재출제: RAM 서브넷 공유, CloudFront Functions vs Lambda@Edge, S3 이벤트 무한 반복 | 모의고사 1회(65문항, 130분) → 약점 확인 → 응시일 판단 |