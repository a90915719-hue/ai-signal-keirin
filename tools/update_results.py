#!/usr/bin/env python3
"""
KCYCLE 경주 결과 → results.json 갱신 스크립트

사용:
  python3 tools/update_results.py --tms 49 --day 2            # 오늘 회차/일차
  python3 tools/update_results.py --url <결과txt주소> --out results.json

결과 원천(KCYCLE 통합경주결과 인쇄용 표):
  https://www.kcycle.or.kr/race/result/general/popup/txt/{연도}/{회차}/{일차}

표 구조: 경주 | 1위 | 2위 | 3위 | 단승식 | 연승식 | 쌍승식 | 복승식 | 삼복승식 | 쌍복승식 | 삼쌍승식
  예) 창원01 | 3 권성오 | 2 최지윤 | 5 이주하 | (3)1.0 | (3)1.1 | (2)1.0 | (3-2)1.4 | (2-3)1.8 | (2-3-5)1.1 | (3-2-5)2.0

- 확정된 경주만 담깁니다(결과 미입력 경주는 자동으로 빠짐).
- 사이트(index.html)는 results.json만 읽으므로, 이 파일만 갱신해 커밋하면 화면에 적중 불이 들어옵니다.
"""
import argparse, json, os, re, sys, urllib.request, datetime, html

URL = "https://www.kcycle.or.kr/race/result/general/popup/txt/{year}/{tms}/{day}"
HEADERS = {"User-Agent": "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36"}
VENUES = ["광명", "창원", "부산", "제주"]


def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def parse(raw):
    rows = []
    body = raw
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", body, flags=re.S):
        cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, flags=re.S)
        if len(cells) < 8:
            continue
        def clean(x):
            x = re.sub(r"<br\s*/?>", " ", x, flags=re.I)
            x = re.sub(r"<[^>]+>", "", x)
            return re.sub(r"\s+", " ", html.unescape(x)).strip()
        c = [clean(x) for x in cells]
        label = c[0]
        v = next((x for x in VENUES if label.startswith(x)), None)
        m = re.search(r"(\d+)\s*$", label)
        if not v or not m:
            continue
        no = int(m.group(1))
        top, names = [], []
        dead_heat = False
        for val in c[1:4]:
            found = re.findall(r"(\d+)\s+([^\d]+?)(?=\s+\d+\s|$)", val)
            if len(found) > 1:
                dead_heat = True
            for num, nm in found:
                top.append(int(num))
                names.append(nm.strip())
        odds_raw = c[4:]
        keys = ["단승", "연승", "쌍승", "복승", "삼복승", "쌍복승", "삼쌍승"]
        odds = {}
        for i, val in enumerate(odds_raw):
            if not val:
                continue
            k = keys[i] if i < len(keys) else f"기타{i}"
            odds[k] = val
        if len(top) >= 3:
            rec = {"venue": v, "no": no, "status": "확정",
                   "top": top[:3], "names": names[:3], "odds": odds}
            if dead_heat:
                rec["note"] = "동착 포함"
            rows.append(rec)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tms", help="회차 (예: 49)")
    ap.add_argument("--day", help="일차 (예: 2)")
    ap.add_argument("--year", default=str(datetime.date.today().year))
    ap.add_argument("--url")
    ap.add_argument("--out", default="results.json")
    a = ap.parse_args()

    url = a.url or URL.format(year=a.year, tms=a.tms, day=a.day)
    raw = fetch(url)
    races = parse(raw)
    # 2026-12-12 김비서: KCYCLE 통합결과에 없는 경주(예: 창원 2~6R·부산 5~6R)를
    # 다른 출처(레이스나우)로 채워 둔 경우, 이 스크립트가 파일을 통째로 덮어써 지워 버린다.
    # 그래서 '외부 출처로 채운 경주'만 기존 파일에서 이어받는다(공식 결과가 우선).
    if os.path.exists(a.out):
        try:old = json.load(open(a.out, encoding="utf-8"))
        except Exception:old = {}
        seen = {(r["venue"], r["no"]) for r in races}
        keep = [r for r in old.get("races", [])
                if r.get("source") and (r["venue"], r["no"]) not in seen]
        if keep:
            races = races + keep
            print("외부 출처 경주 %d개 유지: %s" % (
                len(keep), ", ".join("%s%02dR" % (r["venue"], r["no"]) for r in keep)))
    out = {
        "updated": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "source": url,
        "races": races,
    }
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"{len(races)}경주 확정 → {a.out}")
    for r in races:
        print(f"  {r['venue']}{r['no']:>2}R  {'-'.join(map(str, r['top']))}")


if __name__ == "__main__":
    main()
