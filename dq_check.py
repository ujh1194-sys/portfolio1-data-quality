import pandas as pd

# 1. 원본을 보존하고 검사에 사용할 숫자·날짜 컬럼을 별도로 생성한다.
df = pd.read_csv("portfolio1_orders_raw.csv", dtype=str)
# 공백만 있는 필드는 누락으로 처리한다. 실제 CSV 행 번호(헤더 제외)를 부여한다.
df = df.replace(r"^\s*$", pd.NA, regex=True)
df["row_no"] = df.index + 1
valid_status = ["completed", "cancelled", "pending"]
valid_payment_methods = ["card", "bank_transfer", "kakao_pay"]
# errors="coerce": 변환할 수 없는 값을 NA/NaT로 바꾸고 검사 자체는 계속한다.
df["amount_number"] = pd.to_numeric(df["amount"], errors="coerce")
df.loc[df["amount_number"].isin([float("inf"), float("-inf")]), "amount_number"] = float("nan")
df["order_date_parsed"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")
df["updated_at_parsed"] = pd.to_datetime(df["updated_at"], format="%Y-%m-%d %H:%M:%S", errors="coerce")

# 2. 품질 규칙별 검사 조건 (True = 위반)
# DQ-01 order_id NULL
order_id_null = df["order_id"].isna()
# DQ-02 order_id 중복
duplicate_id = df["order_id"].notna() & df["order_id"].duplicated(keep=False)
# DQ-03 customer_id NULL
customer_null = df["customer_id"].isna()
# DQ-04 status 허용값 위반
status_invalid = ~df["status"].isin(valid_status)
# DQ-05 amount NULL
amount_null = df["amount"].isna()
# DQ-06 amount 0 이하
amount_invalid = df["amount_number"] <= 0
# DQ-07 payment_method 허용값 위반
payment_invalid = ~df["payment_method"].isin(valid_payment_methods)
# DQ-08 미래 order_date
future_date = df["order_date_parsed"] > pd.Timestamp("2026-09-21")
# DQ-09 updated_at 시간 순서 위반
time_invalid = df["updated_at_parsed"] < df["order_date_parsed"]
# DQ-10 amount 형식 오류
amount_format = df["amount"].notna() & df["amount_number"].isna()
# DQ-11 order_date NULL
date_null = df["order_date"].isna()
# DQ-12 order_date 형식 오류
date_format = df["order_date"].notna() & df["order_date_parsed"].isna()
# DQ-13 updated_at NULL
updated_null = df["updated_at"].isna()
# DQ-14 updated_at 형식 오류
updated_format = df["updated_at"].notna() & df["updated_at_parsed"].isna()

# 3. 위반 규칙·조치·우선순위를 누적한다. 여러 오류가 있어도 조치가 덮어쓰이지 않는다.
df["issue_rules"] = ""
df["issue_count"] = 0
df["severity"] = "확인 필요"
df["action"] = ""

# DQ-01
df.loc[order_id_null & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[order_id_null, "issue_rules"] += "order_id NULL"
df.loc[order_id_null, "issue_count"] += 1
df.loc[order_id_null & (df["action"] != ""), "action"] += " | "
df.loc[order_id_null, "action"] += "주문 ID 원본 및 생성·적재 로직 확인"
df.loc[order_id_null, "severity"] = "우선 대응"

# DQ-02
df.loc[duplicate_id & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[duplicate_id, "issue_rules"] += "order_id 중복"
df.loc[duplicate_id, "issue_count"] += 1
df.loc[duplicate_id & (df["action"] != ""), "action"] += " | "
df.loc[duplicate_id, "action"] += "중복 원본 확인 후 중복 제거/정정 검토"
df.loc[duplicate_id, "severity"] = "우선 대응"

# DQ-03
df.loc[customer_null & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[customer_null, "issue_rules"] += "customer_id NULL"
df.loc[customer_null, "issue_count"] += 1
df.loc[customer_null & (df["action"] != ""), "action"] += " | "
df.loc[customer_null, "action"] += "고객 매핑 원본 확인"

# DQ-04
df.loc[status_invalid & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[status_invalid, "issue_rules"] += "status 허용값 위반"
df.loc[status_invalid, "issue_count"] += 1
df.loc[status_invalid & (df["action"] != ""), "action"] += " | "
df.loc[status_invalid, "action"] += "상태 코드 변환 및 입력 로직 확인"

# DQ-05
df.loc[amount_null & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[amount_null, "issue_rules"] += "amount NULL"
df.loc[amount_null, "issue_count"] += 1
df.loc[amount_null & (df["action"] != ""), "action"] += " | "
df.loc[amount_null, "action"] += "주문·결제 원본 금액 확인"
df.loc[amount_null, "severity"] = "우선 대응"

# DQ-06
df.loc[amount_invalid & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[amount_invalid, "issue_rules"] += "amount 0 이하"
df.loc[amount_invalid, "issue_count"] += 1
df.loc[amount_invalid & (df["action"] != ""), "action"] += " | "
df.loc[amount_invalid, "action"] += "주문·결제 원본 금액 확인"
df.loc[amount_invalid, "severity"] = "우선 대응"

# DQ-07
df.loc[payment_invalid & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[payment_invalid, "issue_rules"] += "payment_method 허용값 위반"
df.loc[payment_invalid, "issue_count"] += 1
df.loc[payment_invalid & (df["action"] != ""), "action"] += " | "
df.loc[payment_invalid, "action"] += "결제수단 코드 기준 확인"

# DQ-08
df.loc[future_date & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[future_date, "issue_rules"] += "미래 order_date"
df.loc[future_date, "issue_count"] += 1
df.loc[future_date & (df["action"] != ""), "action"] += " | "
df.loc[future_date, "action"] += "주문 생성 시각 및 적재 로직 확인"
df.loc[future_date, "severity"] = "우선 대응"

# DQ-09
df.loc[time_invalid & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[time_invalid, "issue_rules"] += "updated_at 시간 순서 위반"
df.loc[time_invalid, "issue_count"] += 1
df.loc[time_invalid & (df["action"] != ""), "action"] += " | "
df.loc[time_invalid, "action"] += "시간대 및 갱신 로직 확인"

# DQ-10
df.loc[amount_format & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[amount_format, "issue_rules"] += "amount 형식 오류"
df.loc[amount_format, "issue_count"] += 1
df.loc[amount_format & (df["action"] != ""), "action"] += " | "
df.loc[amount_format, "action"] += "금액 형식 및 적재 로직 확인"
df.loc[amount_format, "severity"] = "우선 대응"

# DQ-11
df.loc[date_null & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[date_null, "issue_rules"] += "order_date NULL"
df.loc[date_null, "issue_count"] += 1
df.loc[date_null & (df["action"] != ""), "action"] += " | "
df.loc[date_null, "action"] += "주문 날짜 원본 확인"
df.loc[date_null, "severity"] = "우선 대응"

# DQ-12
df.loc[date_format & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[date_format, "issue_rules"] += "order_date 형식 오류"
df.loc[date_format, "issue_count"] += 1
df.loc[date_format & (df["action"] != ""), "action"] += " | "
df.loc[date_format, "action"] += "주문 날짜 형식 확인"
df.loc[date_format, "severity"] = "우선 대응"

# DQ-13
df.loc[updated_null & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[updated_null, "issue_rules"] += "updated_at NULL"
df.loc[updated_null, "issue_count"] += 1
df.loc[updated_null & (df["action"] != ""), "action"] += " | "
df.loc[updated_null, "action"] += "갱신 시각 원본 확인"

# DQ-14
df.loc[updated_format & (df["issue_rules"] != ""), "issue_rules"] += " | "
df.loc[updated_format, "issue_rules"] += "updated_at 형식 오류"
df.loc[updated_format, "issue_count"] += 1
df.loc[updated_format & (df["action"] != ""), "action"] += " | "
df.loc[updated_format, "action"] += "갱신 시각 형식 확인"

# 4. 규칙별 결과와 문제 행 추출
quality_summary = pd.DataFrame({
    "rule_id": ['DQ-01', 'DQ-02', 'DQ-03', 'DQ-04', 'DQ-05', 'DQ-06', 'DQ-07', 'DQ-08', 'DQ-09', 'DQ-10', 'DQ-11', 'DQ-12', 'DQ-13', 'DQ-14'],
    "품질 규칙": ['order_id NULL', 'order_id 중복', 'customer_id NULL', 'status 허용값 위반', 'amount NULL', 'amount 0 이하', 'payment_method 허용값 위반', '미래 order_date', 'updated_at 시간 순서 위반', 'amount 형식 오류', 'order_date NULL', 'order_date 형식 오류', 'updated_at NULL', 'updated_at 형식 오류'],
    "오류 행 수": [order_id_null.sum(), duplicate_id.sum(), customer_null.sum(), status_invalid.sum(), amount_null.sum(), amount_invalid.sum(), payment_invalid.sum(), future_date.sum(), time_invalid.sum(), amount_format.sum(), date_null.sum(), date_format.sum(), updated_null.sum(), updated_format.sum()]
})
report_columns = ["row_no", "order_id", "order_date", "customer_id", "status", "amount", "payment_method", "region", "updated_at", "issue_rules", "issue_count"]
issue_rows = df[df["issue_count"] > 0].copy()
issue_rows[report_columns].to_csv("quality_issues.csv", index=False, encoding="utf-8-sig")
final_report = issue_rows[report_columns + ["severity", "action"]].copy()
final_report["severity_order"] = 2
final_report.loc[final_report["severity"] == "우선 대응", "severity_order"] = 1
final_report = final_report.sort_values(["severity_order", "issue_count", "row_no"], ascending=[True, False, True])
final_report = final_report.drop(columns=["severity_order"])
final_report.to_csv("quality_operations_report.csv", index=False, encoding="utf-8-sig")
quality_summary.to_csv("quality_summary.csv", index=False, encoding="utf-8-sig")

# 5. 지표 계산 및 Control Matrix 갱신
total_rows = len(df)
issue_row_count = len(issue_rows)
issue_rate = 0.0
rule_monitoring = quality_summary.copy()
rule_monitoring["전체 행 수"] = total_rows
rule_monitoring["오류율(%)"] = 0.0
if total_rows > 0:
    issue_rate = round(issue_row_count / total_rows * 100, 2)
    rule_monitoring["오류율(%)"] = (rule_monitoring["오류 행 수"] / total_rows * 100).round(2)
rule_monitoring = rule_monitoring.sort_values(["오류 행 수", "rule_id"], ascending=[False, True])
rule_monitoring.to_csv("quality_rule_monitoring.csv", index=False, encoding="utf-8-sig")
quality_kpi = pd.DataFrame({
    "전체 행 수": [total_rows],
    "문제 행 수": [issue_row_count],
    "문제 행 비율(%)": [issue_rate],
    "우선 대응 행 수": [(issue_rows["severity"] == "우선 대응").sum()],
    "확인 필요 행 수": [(issue_rows["severity"] == "확인 필요").sum()],
    "문제 발생 규칙 수": [(quality_summary["오류 행 수"] > 0).sum()],
    "전체 규칙 수": [len(quality_summary)]
})
quality_kpi.to_csv("quality_kpi.csv", index=False, encoding="utf-8-sig")
# ID를 기준으로 매칭 (SQL JOIN과 같은 개념). 기존 위험·담당자 정보는 유지한다.
control = pd.read_csv("control_matrix.csv")
control = control.drop(columns=["actual_issue_count", "status"])
control = control.merge(quality_summary[["rule_id", "오류 행 수"]], on="rule_id", how="left")
control = control.rename(columns={"오류 행 수": "actual_issue_count"})
control["status"] = "PASS"
control.loc[control["actual_issue_count"] > 0, "status"] = "FAIL"
control.to_csv("control_matrix.csv", index=False, encoding="utf-8-sig")

# SQL 대조용: 형식 변환 단계의 결과를 저장한다. 원본은 바꾸지 않는다.
normalized = df[["row_no", "order_id", "customer_id", "status", "payment_method", "amount", "amount_number", "order_date", "order_date_parsed", "updated_at", "updated_at_parsed"]].copy()
normalized = normalized.rename(columns={"amount": "amount_raw", "order_date": "order_date_raw", "updated_at": "updated_at_raw"})
normalized["order_date_parsed"] = normalized["order_date_parsed"].dt.strftime("%Y-%m-%d %H:%M:%S")
normalized["updated_at_parsed"] = normalized["updated_at_parsed"].dt.strftime("%Y-%m-%d %H:%M:%S")
normalized.to_csv("normalized_orders.csv", index=False, encoding="utf-8-sig")
print(quality_summary.to_string(index=False))
print(quality_kpi.to_string(index=False))
