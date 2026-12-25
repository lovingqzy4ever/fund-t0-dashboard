import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

DATA = Path("基金T0净值记录.json")
API = "https://api.fund.eastmoney.com/f10/lsjz"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
    "Referer": "https://fund.eastmoney.com/",
    "Accept": "application/json, text/plain, */*",
}


def main():
    data = json.loads(DATA.read_text(encoding="utf-8-sig"))
    check_date = datetime.now(ZoneInfo("Asia/Shanghai")).date().isoformat()
    history_by_date = {row["date"]: row for row in data.get("history", [])}
    failures = []

    for code, fund in data["funds"].items():
        try:
            response = requests.get(
                API,
                params={"fundCode": code, "pageIndex": 1, "pageSize": 20},
                headers=HEADERS,
                timeout=25,
            )
            response.raise_for_status()
            payload = response.json()
            rows = (payload.get("Data") or {}).get("LSJZList") or []
            latest = next(
                (row for row in rows if row.get("FSRQ") and row.get("DWJZ")),
                None,
            )
            if not latest:
                raise ValueError("净值接口没有返回有效的单位净值记录")

            nav_date = latest["FSRQ"]
            nav = float(latest["DWJZ"])
            if nav_date >= fund.get("date", "0000-00-00"):
                fund.update(
                    nav=nav,
                    date=nav_date,
                    source=f"https://fund.eastmoney.com/f10/lsjz_{code}.html",
                    status=f"已核实正式净值 · {nav_date}",
                )
                history_by_date.setdefault(nav_date, {"date": nav_date})[code] = nav
            else:
                fund["status"] = f"接口最新日期 {nav_date} 早于已有记录，保留 {fund['date']}"
                failures.append(f"{code}: 接口日期倒退到 {nav_date}")
        except Exception as exc:
            fund["status"] = f"自动查询失败，沿用 {fund.get('date', '未知')} · {type(exc).__name__}"
            failures.append(f"{code}: {type(exc).__name__}: {exc}")

    data["checked"] = check_date
    data["history"] = sorted(history_by_date.values(), key=lambda row: row["date"])
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Checked at {check_date}; {len(data['funds']) - len(failures)} funds refreshed, {len(failures)} unresolved.")
    for failure in failures:
        print(f"WARNING {failure}")


if __name__ == "__main__":
    main()
