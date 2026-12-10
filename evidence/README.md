# 실행 및 시각화 증빙
- `dq_execution.txt`: 원본 CSV 검사 출력 (124행, 23문제 행)
- `sql_execution.txt`: 원본 14개 규칙의 Python/SQL 위반 행 번호 대조
- `edge_test_results.csv`, `edge_operations_report.csv`, `edge_sql_comparison.csv`, `edge_execution.txt`: 별도의 17행 가상 예외 입력 검사 (17/17 기대 결과 일치)
- `empty_execution.txt`: 헤더만 있는 입력에서 0행 처리
- `quality_dashboard.png`: 현재 CSV를 Python으로 시각화한 이미지. Tableau 원본 및 실행 화면 아님.

## Tableau 워크북 및 검증
- [최신 CSV 연결 워크북](../tableau/quality_dashboard.twbx): 기존 4개 시트와 대시보드 레이아웃을 보존하고 구버전 Hyper 추출을 제거한 뒤 최신 CSV 두 개를 패키지에 포함했습니다. 기존 필드 정의와 호환되도록 표시용 CSV는 기존 컬럼만 선택했습니다. 최신 전체 CSV는 저장소 루트에 있습니다.
- [원본](../source_reference/tableau_original.twbx): 2026-09-29 추출 데이터, 9개 규칙 시기. 변경하지 않았습니다.
- [별도 연습용 Excel](../source_reference/tableau_practice_orders.xlsx): 주문 30행, 현재 124행 프로젝트와 별개입니다.
- 패키지 무결성, XML, 필드명, 내장 CSV 14행/1행, 시트 4개 및 대시보드 1개 보존을 검증했습니다. Tableau 앱에서 열기·렌더링·Hyper 재생성은 미검증입니다.
- Tableau Desktop/Public에서 최신 연결본을 열어 `대시보드 1`에서 문제 행 23, 비율 18.55%, 우선 대응 13, 규칙별 오류율 14개를 확인하세요. 연결 파일을 찾으라는 창이 표시되면 패키지 내부 Data 폴더의 CSV 또는 저장소 루트의 동일 이름 CSV를 선택하세요. Tableau Public에 게시할 경우 추출을 생성한 후 저장하세요.
- 최신 시각화 PNG는 실제 CSV를 Python으로 그린 것으로 Tableau 실행 화면은 아닙니다.
