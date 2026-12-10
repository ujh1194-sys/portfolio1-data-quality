# 주문 데이터 품질 모니터링

가상 주문 CSV에서 품질 규칙 위반 행을 찾아 규칙별 건수, 대응 우선순위, 후속 조치를 정리하는 개인 학습 프로젝트입니다. Python/pandas와 SQL의 검사 결과를 원본 행 번호 단위로 비교했습니다.

![품질 검사 결과](evidence/quality_dashboard.png)

## 결과
| 항목 | 값 |
|---|---:|
| 원본 주문 행 | 124 |
| 검사 규칙 | 14 |
| 위반 규칙 발생 | 8 |
| 문제 행 (중복 집계 제외) | 23 |
| 문제 행 비율 | 18.55% |
| 우선 대응 / 확인 필요 | 13 / 10 |
| Python/SQL 위반 행 일치 | 14/14 |
| 예외 입력 기대 결과 일치 | 17/17 |

23행에서 총 25건의 규칙 위반이 발생했습니다. 18.55%는 가상 데이터의 문제 행 비율이며 개선율이 아닙니다. 기존 9개 규칙에 금액 형식, 주문 날짜 및 갱신 시각의 누락·형식 검사 5개를 추가했습니다. 기존 원본 데이터는 변경하지 않았습니다.

## 검사 범위 및 기준
- 완전성: 주문·고객 ID, 금액, 주문 날짜, 갱신 시각의 누락
- 유일성: NULL이 아닌 주문 ID의 중복 (중복 그룹의 모든 행)
- 유효성: 상태·결제수단 허용값, 금액 형식·양수, 날짜 형식, 미래 주문
- 일관성: 갱신 시각이 주문 날짜보다 이전인지 검사
- 기준일은 실습 조건인 2026-09-21. 데이터에 표준 날짜/시각 형식을 가정하고 공백값은 누락으로 분류합니다. 다른 컬럼의 업무 규칙이나 누락된 컬럼/파일 복구 등은 검사 범위 밖입니다.
- 운영 대응 우선순위는 `quality_rule_catalog.csv` 기준. `severity` 컬럼명은 기존 형식을 유지한 것이며 의미는 우선 대응 여부입니다.

## 실행
Python 3와 pandas 2.2.3으로 확인했습니다. 저장소 폴더에서:
```bash
pip install pandas==2.2.3
python dq_check.py
python run_sql.py
```
첫 프로그램은 품질 결과 CSV와 `normalized_orders.csv`를 갱신합니다. SQL은 `quality_checks.sql`의 SELECT, WHERE, GROUP BY, HAVING을 실행하며, 비교 결과를 `sql_comparison.csv`에 기록합니다. 형식 변환은 Python과 SQL에서 공유하므로 파싱 자체를 독립적으로 검증하는 것은 아닙니다.

## 주요 산출물
| 파일 | 설명 |
|---|---|
| portfolio1_orders_raw.csv | 가상 원본 (유지) |
| dq_check.py / quality_checks.sql | Python / SQL 검사 |
| quality_rule_catalog.csv / control_matrix.csv | 규칙 정의 및 통제 결과 (자동 갱신) |
| quality_summary.csv / quality_issues.csv | 규칙별 위반 및 문제 행 상세 |
| quality_operations_report.csv | 대응 우선순위 및 후속 조치 |
| quality_rule_monitoring.csv / quality_kpi.csv | 품질 지표 |
| sql_comparison.csv | 위반 행 번호 대조 |
| fixtures/edge_orders.csv | 별도 예외 테스트 입력 |
| evidence/ | [검증 로그와 시각화](evidence/README.md) |
| tableau/quality_dashboard.twbx | 최신 데이터 추출 포함 워크북 (Tableau Public 화면 확인) |
| source_reference/ | 기존 Excel·Tableau 및 별도 연습용 파일 보존 |

## 예외 입력 검증
별도 작업 폴더에 코드, SQL, Control Matrix를 복사한 뒤 `fixtures/edge_orders.csv`를 `portfolio1_orders_raw.csv`라는 이름으로 저장하여 두 명령을 실행합니다. 원본 저장소에서 데이터를 교체하지 않습니다. 기대값과 실제 결과는 [예외 검사 기록](evidence/edge_test_results.csv)에 있습니다. 빈 입력도 별도로 확인했습니다.

## 범위 및 AI 활용
실제 운영 데이터가 아닌 개인 학습 프로젝트입니다. 코드와 문서 구성에 생성형 AI의 도움을 받았습니다. 기본 CSV 읽기, 조건 필터링, NULL/중복, SQL 조회·집계·결합 개념을 중심으로 구성했습니다. 형식 오류를 처리하는 `errors="coerce"`와 SQL JOIN에 대응하는 pandas `merge` 등은 보완에 필요한 최소 문법입니다. `run_sql.py`는 CSV를 SQLite에 적재하고 결과를 대조하는 실행 보조 도구입니다. 최신 대시보드는 Python으로 생성한 실제 CSV 기반 시각화이며 Tableau 실행 화면은 아닙니다. 기존 Tableau 워크북의 시트 4개와 대시보드 레이아웃을 유지한 [최신 추출 포함 워크북](tableau/quality_dashboard.twbx)을 포함했습니다. Tableau Public에서 최신 CSV를 연결하고 대시보드의 문제 행 23건, 비율 18.55%, 우선 대응 13건 및 추가 규칙 표시를 확인한 뒤 저장했습니다. 저장본의 ZIP 무결성, 두 Hyper 추출 파일 및 연결 설정, GitHub 업로드 파일 일치를 확인했습니다. Hyper 내부 데이터의 독립 조회 및 저장본 재실행은 별도로 검증하지 않았습니다. [원본 워크북](source_reference/tableau_original.twbx)과 별도 연습용 Excel(30행)은 참고자료로 보존했습니다. [검증 및 열기 방법](evidence/README.md)을 참고하세요.
