# DevOps Journey Roadmap

## 목표 (겨울방학 2026-12-21 ~ 2027-02-28)
- AWS SAA 취득
- 포트폴리오: EC2 접속 불가 진단 CLI 완성
- 영어: 한국어로 떠오른 생각을 영어로 바로 꺼내기 (DevOps 영어 TIL 중심)
- 토익: 아주 가볍게 감 유지 (졸업요건 600점, 졸업 전까지)

## 완료한 것
- [x] 레포 정리 (2026-11-17): README 과장 수정, 위험 스크립트 안전조치, broken-baseline 태그
- [x] 프로젝트 세팅 (2026-12-12): 지침, roadmap, infra-state, CLAUDE.md 갱신, Issues 4개, TIL 템플릿
- [x] Terraform 수정 (2026-12-21): 퍼블릭 IP, key_name, user_data(Nginx), 루트 outputs, 안 쓰는 변수·Name 태그 정리. apply → curl → destroy 검증, 포스트모템(<폴더>/)

## 일정
| 주차 | 기간 | 내용 |
|---|---|---|
| 0 | 12/18~20 → 12/21 완료 (1주차와 병행) | Terraform 수정, Claude Code UI 수정(아직 안함)
| 1~2 | 12/21~1/2 | SAA 강의·실습, tmux 기본 |
| 3 | 1/3~13 | 여행. 영어는 Anki와 retell만 |
| 4~5 | 1/14~24 | SAA + 모의고사 |
| 6 | 1/25~31 | SAA 응시 (1월 초에 미리 예약) |
| 7~9 | 2/1~21 | 진단 CLI + GitHub Actions CI |
| 10 | 2/22~28 | TODO 정리, README·구성도, 방학 회고 |

밀리면 10주차 버퍼부터 쓴다. 그래도 부족하면 TODO 정리를 3학년 1학기로 넘긴다.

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
- 점검 순서: 퍼블릭 IP → 라우트 테이블 IGW → SG 인바운드 → NACL → 인스턴스 상태, 단계별 PASS/FAIL
- 범위: argparse + 표준 라이브러리 + boto3(읽기 전용, claude-readonly 프로필) + 테스트 + README 구성도. 여기까지만
- exit code: 전부 PASS면 0, 하나라도 FAIL이면 1. API 호출에 timeout
- 작업 방식: feature 브랜치 → PR → 셀프 리뷰 → merge. 시작할 때 main에 branch protection
- 완료 기준: broken-baseline 상태에서 FAIL, 수정본에서 PASS 확인, 테스트 통과, 포스트모템 1개(영어)

### 7~9주차: GitHub Actions CI
- 범위: terraform fmt -check, terraform validate, black --check
- 완료 기준: PR에서 CI가 돌고, 일부러 포맷을 깨뜨렸을 때 CI가 실패하는 것 확인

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

## 진행 기록
| 날짜 | 한 것 | 막힌 것 | 다음 |
|---|---|---|---|
| 2026-12-12 | 프로젝트 세팅 완료 (지침, roadmap, infra-state, CLAUDE.md, Issues, TIL 템플릿) | - | 0주차 Terraform 수정 (12/18~) |
| 2026-12-21 | Terraform 수정 완료, apply→curl→destroy 검증, 포스트모템(<폴더>/) | 0주차 미착수 → 1주차 병행으로 변경 (당일 완료, SAA 일정 영향 없음) | SAA 강의 시작, tmux 기본 |