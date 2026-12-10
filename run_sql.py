# SQL 실행 보조 도구: CSV를 SQLite에 적재하고 각 SELECT 결과를 CSV로 저장한다.
# 학습 대상은 .sql 파일의 SELECT/WHERE/JOIN/GROUP BY이다.
import sqlite3
import pandas as pd

connection = sqlite3.connect(":memory:")
pd.read_csv("normalized_orders.csv").to_sql("orders", connection, index=False)

# 쿼리 순서는 규칙 정의서 또는 테스트 결과의 ID 순서와 동일하다.
queries = open("quality_checks.sql", encoding="utf-8").read().split(";")
summary = pd.read_csv("quality_summary.csv")
issues = pd.read_csv("quality_issues.csv")
comparison = []
for i, query in enumerate(queries[:-1]):
    sql_rows = pd.read_sql_query(query, connection)["row_no"].tolist()
    rule_name = summary.loc[i, "품질 규칙"]
    python_rows = issues[issues["issue_rules"].str.contains(rule_name, regex=False, na=False)]["row_no"].tolist()
    # 정확히 같은 행의 동일 규칙인지 비교하기 위해 구분된 규칙 이름을 재확인한다.
    python_rows = [row for row in python_rows if rule_name in issues.loc[issues["row_no"] == row, "issue_rules"].iloc[0].split(" | ")]
    comparison.append({"rule_id": summary.loc[i, "rule_id"], "python_rows": len(python_rows), "sql_rows": len(sql_rows), "row_match": sorted(python_rows) == sorted(sql_rows), "sql_row_numbers": str(sql_rows)})
result = pd.DataFrame(comparison)
result.to_csv("sql_comparison.csv", index=False, encoding="utf-8-sig")
print(result.to_string(index=False))
if not result["row_match"].all():
    raise SystemExit("Python/SQL mismatch")
connection.close()
