# 실행 및 시각화 증빙
- `dq_execution.txt`: 원본 CSV 검사 출력 (124행, 23문제 행)
- `sql_execution.txt`: 원본 14개 규칙의 Python/SQL 위반 행 번호 대조
- `edge_test_results.csv`, `edge_operations_report.csv`, `edge_sql_comparison.csv`, `edge_execution.txt`: 별도의 17행 가상 예외 입력 검사 (17/17 기대 결과 일치)
- `empty_execution.txt`: 헤더만 있는 입력에서 0행 처리
- `quality_dashboard.png`: 현재 CSV를 Python으로 시각화한 이미지. Tableau 원본 및 실행 화면 아님.

## Tableau 워크북 및 검증
- [최신 추출 포함 워크북](../tableau/quality_dashboard.twbx): 최신 CSV 두 개를 Tableau Public에서 연결하고 대시보드를 확인한 후 저장한 파일입니다. 기존 4개 시트와 대시보드 구성을 유지했으며 최신 CSV는 저장소 루트에 있습니다.
- [원본](../source_reference/tableau_original.twbx): 2026-09-29 추출 데이터, 9개 규칙 시기. 변경하지 않았습니다.
- [별도 연습용 Excel](../source_reference/tableau_practice_orders.xlsx): 주문 30행, 현재 124행 프로젝트와 별개입니다.
- Tableau Public 화면에서 문제 행 23, 비율 18.55%, 우선 대응 13 및 추가 규칙 표시를 확인했습니다. 저장본의 ZIP 무결성, XML의 두 추출 활성화 설정과 내장 Hyper 파일 2개, 시트 4개 및 대시보드 1개, GitHub 파일 해시 일치를 확인했습니다. Hyper 내부 데이터의 독립 조회와 저장본 재실행은 미검증입니다.
- Tableau Desktop/Public에서 최신 추출 포함 워크북을 열어 `대시보드 1`을 확인할 수 있습니다. 데이터를 갱신할 경우 저장소 루트의 최신 CSV를 연결한 뒤 추출을 갱신합니다.
- 최신 시각화 PNG는 실제 CSV를 Python으로 그린 것으로 Tableau 실행 화면은 아닙니다.
