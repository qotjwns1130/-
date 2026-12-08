# 성적 계산기

Python과 Streamlit을 기반으로 학기별 이수 학점·취득 평점(4.5만점)·총점을 계산하고, 다음 학기 목표 평균 평점 달성 기준을 안내하는 웹 애플리케이션입니다.

## 팀원과 작업

| 팀원 | 담당 |
| :--- | :--- |
| 배서준 | 과목 수 설정, 과목명·학점·등급 입력 폼 및 다중 과목 화면 배치 UI 구성 (`feature/grade`) |
| 노혜준 | 등급별 평점표(A+~F) 기준 반영, 이수 학점·취득 평점·총점 및 목표 평점 계산 로직 구현 (`feature/grade`) |
| 이위진 | 결과 지표 출력 화면 구성, 시뮬레이터 안내 메시지 처리 및 저장소 문서·통합 점검 (`feature/grade`, `main`) |
| 박지원 | 예외 상황 및 입력 검증 처리, 실행 환경 점검 및 테스트 지원 (`feature/grade`) |

## 실행

1. 가상 환경을 만들고 패키지를 설치합니다.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install streamlit
