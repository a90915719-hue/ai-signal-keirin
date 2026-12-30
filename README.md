# 🚤 경정 AI 신호등 (ai-signal-keirin)

KBOAT 공식 확정출주표와 공단 AI(rankingpredict)를 바탕으로 만든 모바일 경정 번호 분석 보드입니다. PWA로 홈 화면에 설치해 앱처럼 쓸 수 있습니다.

> **2026-12-30 제53회차 1일차(미사리)부터 전 경주 번호 분석 보드**: `index.html`은 `upset_races.json` 하나로 17경주를 그립니다. 경주마다 **4두 전광판 큰 번호(1착 유력 · 2·3착 유력 · 3착 연계 · 복병/차선)**, **쌍승·삼복승·삼쌍승 추천 번호**, **1~6번 전 선수 라인업(공단 AI %·득점·모터·보트·6개월 코스·F/L·최근8)**을 보여줍니다.
> 상단 탭 `전체 17 / 초집중 3 / 터지는 13 / 온라인 3` + 예상가 필터 칩 + 1~17R 점프 버튼.

- 대상: 2026-12-30 (수) 미사리 경정 제53회차 1일차 — 1~14R 플라잉 1200m, 15~17R 온라인 1535m, 1R 11:40 ~ 17R 17:57
- 데이터: KBOAT 확정출주표 53-1(08:45 파싱) · KBOAT rankingpredict 53-1 공단 AI 우승확률(08:44) · 예상가 ARS 번호 미공개 지정(빨간화살·이성용·임병준·이경석·송강호 + 바다 00:17)
- 번호 산출: 공단 AI(42%) + 최근 6회 평균득점(16%) + 연대율·삼연대율·승률(20%) + 모터·보트 연대율(14%) + 6개월 자기코스 연대율(8%) − 출발위반(F) 감점.
  - 1번 칸은 **공단 AI 상위 3명 안**에서만 고른다. **6번 코스 최고득점자**(6R 한성근·9R 이주영)는 1착 자리에서 빼고 2착 받침으로만 쓴다.

## 데이터 스키마 (`upset_races.json`)

```json
{
  "target_date": "2026-12-30",
  "meeting": "미사리 경정 제53회차 1일차 (2026 시즌 마지막 회차)",
  "status": "ready",
  "updated_at": "…", "ai_source": "…", "next_check": "…",
  "sources": { "파워레이스": [{"name":"빨간화살","ars":"060-300-7703"}], "코리아레이스": [...], "유튜브": [...] },
  "backtest_52": { "12-23": {"ars_avg":9.6,"ars_count":14,"zero_avg":6.3,"zero_count":3,"top_hits":["13R 32.6배"]}, "note":"…" },
  "notices": [ {"kind":"key|warn|note|pend","text":"…"} ],
  "races": [ {
    "race": 13, "time": "16:21", "type": "플라잉 1200m", "online": false,
    "ars_count": 6, "grade": "초집중 · 메인", "analysts": ["빨간화살","…","바다"],
    "reason": "예상가 지정 사유 원문", "point": "핵심 포인트 한 줄",
    "ai_top": [ {"n":5,"name":"이동준","p":21.93}, … ],
    "slots": [ {"slot":1,"role":"1착 유력","n":5,"name":"이동준","comp":91.7,"why":"…","tag":"AI 1위"}, … 4개 ],
    "combos": { "쌍승": [{"p":"5-3","tag":"주력"},…], "삼복승": […], "삼쌍승": […] },
    "warn": "⚠ 경고(있을 때만)", "dark_horses": ["2 오상현 — 득점 … · 모터 …"],
    "note_ai": "공단 AI 1~3위: …", "note_both": "모터·보트 동시 2위: …",
    "lineup": [ {"n":1,"name":"조규태","cls":"14기/B1","w":60,"ai":13.59,"score":3.84,"score_rank":4,
                 "win":9.1,"rate2":9.1,"rate3":31.8,"motor":35.8,"motor_rank":4,"motor_no":"064",
                 "boat":21.7,"boat_rank":6,"boat_no":"047","course":"60.0%/5회","recent8":"6566 3453",
                 "fl":"F0L0","note":"","comp":43.6,"flags":["복병","복병후보"]}, … 6명 ]
  } ]
}
```

- `grade`에 `초집중`이 들어가면 초집중 탭(13R·6R·8R 우선순위), `ars_count > 0`이면 터지는 탭, `online: true`면 온라인 탭에 들어갑니다.
- 빌더: `work/keirin/kboat_1230/build_board.py` (확정출주표 파서 `parse_decision.py` → `decision_53_1.json`).

## 결과 자동 갱신 메모 (2026-12-30 복구)

`index.html`은 `results.json`을 60초마다 `fetch('./results.json?t=' + Date.now(), {cache:'no-store'})`로 다시 받아 ① 상단 `#resbar`(확정 N/17경주 · 적중 N건 + 🔄 결과 새로고침) ② 각 경주 카드 안 결과표 박스(1·2·3착 보트색 번호 + 선수명 + 쌍승/복승/삼복승/삼쌍승 확정배당 + 1번 칸 1착·2번 칸 3착 내·4두 삼복·쌍승·삼복승·삼쌍승 적중 배지)를 그립니다. 미확정 경주는 `⏳ N R 결과 대기`로 표시됩니다.

### `results.json` 스키마 (2026-12-30 미사리 제53회 1일차)

```json
{
 "updated": "2026-12-30T11:50:42+09:00",
 "source": "https://www.kboat.or.kr/race/result/general/popup/txt/2026/53/1",
 "venue": "미사리", "date": "2026-12-30", "round": 53, "day": 1,
 "races": [ {
   "venue": "미사리", "no": 1, "status": "확정",
   "top": [1, 4, 5], "names": ["이 인", "이진우", "신동길"],
   "odds": { "단승": "(1)1.7", "연승": "(1)1.2 (4)1.2", "쌍승": "(1-4)3.1", "복승": "(1-4)1.7",
             "삼복승": "(1-4-5)4.9", "쌍복승": "(1-4-5)9.8", "삼쌍승": "(1-4-5)11.2" }
 } ]
}
```

- 수집: `work/keirin/kboat_1230/fetch_results.py` — KBOAT 텍스트 모드 팝업(`https://www.kboat.or.kr/race/result/general/popup/txt/2026/53/1`)에서 **확정된 경주만** 파싱해 `results.json`을 갱신합니다. (`--tms 53 --day 1`)
- `results.json`·`upset_races.json`은 `sw.js`에서 캐시 우회(no-store)로 매번 새로 받습니다. `sw.js`의 `CACHE` 버전은 `ai-signal-keirin-v20261230c`.
