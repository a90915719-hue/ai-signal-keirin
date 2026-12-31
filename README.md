# 🚤 경정 AI 신호등 (ai-signal-keirin)

KBOAT 공식 확정출주표와 공단 AI(rankingpredict)를 바탕으로 만든 모바일 경정 번호 분석 보드입니다. PWA로 홈 화면에 설치해 앱처럼 쓸 수 있습니다.

> **2026-12-31 제53회차 2일차(미사리) — v2 레이아웃**: `index.html`은 `upset_races.json` 하나로 17경주를 그립니다. 12-30(53-1) 복기로 확정된 원칙을 반영했습니다.
> - **안쪽 코스(1~3번) 우선·바깥 대가리 금지**: 1번 칸(A축)은 `공단 AI 상위 3위 ∩ 1~3번 인코스` 중 종합 1순위. 2번 칸(B축)은 남은 AI 상위권 인코스 → 없으면 AI 순번(예: 10R 4번 주은석은 B축 병기 + 주의 배지).
> - **일반 경주 = 양두(A⇄B)**: 쌍승 `A-B`(양두 주력)·`B-A`(양두 역순)·`A-C`(방어)·`A-D` / 복승 `A-B`·`A-C` / 삼복승·삼쌍승을 카드 맨 위에 크게.
> - **터지는 경주(ARS 집중) = ⚠ 단독 대가리 금지**: 빨간 배지 + 삼복승 4두 박스(4구멍)·복승 6쌍·쌍승 12쌍·삼쌍승 4조합. `ars_count > 0`이면 자동 전환.
> - 상단 탭 `전체 17 / 초집중 / 터지는 / 온라인 3` (0건 탭은 숨김) + 예상가 필터 칩 + 1~17R 점프 버튼 + 어제 복기 배너 2줄.

- 대상: 2026-12-31 (목) 미사리 경정 제53회차 2일차 — 1~14R 플라잉 1200m, 15~17R 온라인 1535m, 1R 11:40 ~ 17R 17:57
- 데이터: KBOAT 확정출주표 53-2(06:32 파싱, 09:25 변동 없음) · KBOAT rankingpredict 53-2 공단 AI 우승확률(06:30:18) · 예상가 ARS 번호 미공개 지정 **13경주**(09:25 게시 7명 — 이경석·임병준·보트클래스·송강호·빨간화살 추가, 바다 미게시), 카드에 `🔥 ARS N명`·`⚠ 단독 대가리 금지` 배지
- 번호 산출: 공단 AI(42%) + 최근 6회 평균득점(16%) + 연대율·삼연대율·승률(20%) + 모터·보트 연대율(14%) + 6개월 자기코스 연대율(8%) − 출발위반(F) 감점.
  - A축: 공단 AI 상위 3위 ∩ 1~3번 인코스 중 종합 1순위 → 없으면 인코스 중 종합 1순위.
  - B축: 남은 AI 상위 3위 중 인코스 우선(종합) → 인코스가 없으면 AI 순번.
  - C: 남은 선수 중 종합 1순위. D: 다음 종합 순위(모터·보트·득점 상위 2위 지표가 있으면 `복병`, 없으면 `차선`).

## ARS(.md) 수령 시 반영 방법

`work/keirin/kboat_1231/build_board.py`의 `ARS_BY_ANALYST`에 `{"빨간화살": [6, 8, 13], ...}`(분석가별 경주 번호)를, `REASON`에 경주별 지정 사유 원문을 채우고 다시 실행하면

- `ars_count`·`analysts`·`grade`(5명 이상 `초집중`, 3~4 `집중`, 1~2 `단독`, 0 `일반`)·`upset_mode: true`
- `combos`가 4두 박스(삼복승 4 · 복승 6 · 쌍승 12 · 삼쌍승 4)로 자동 교체
- `hot_races`(초집중)·`ars_order`(터지는) 자동 계산, `ars_loaded: true` → 카드에 `🔥 ARS N명`과 `⚠ 단독 대가리 금지` 배지, 상단 초집중 요약·탭 복귀

됩니다. `sw.js`의 `CACHE` 버전만 올려 푸시하면 됩니다.

## 데이터 스키마 (`upset_races.json`)

```json
{
  "target_date": "2026-12-31",
  "meeting": "미사리 경정 제53회차 2일차 (2026-12-31 목)",
  "status": "ready_partial", "ars_loaded": false,
  "updated_at": "…", "ai_source": "…", "next_check": "…",
  "recap": ["🔁 어제(12-30) 복기 ① …", "🔁 어제 복기 ② …"],
  "hot_races": [], "ars_order": [],
  "sources": { "파워레이스": [{"name":"빨간화살","ars":"060-300-7703"}], "코리아레이스": [...], "유튜브": [...] },
  "backtest": { "12-30 (53-1)": {"ars_avg":41.8,"ars_count":13,"zero_avg":6.6,"zero_count":4,"top_hits":["12R 376.7배", …]}, "note":"…" },
  "notices": [ {"kind":"key|warn|note|pend","text":"…"} ],
  "races": [ {
    "race": 10, "time": "15:09", "type": "플라잉 1200m", "online": false,
    "ars_count": 0, "grade": "일반", "analysts": [], "upset_mode": false,
    "reason": "", "point": "핵심 포인트 한 줄",
    "ai_top": [ {"n":4,"name":"주은석","p":21.93}, … ],
    "slots": [ {"slot":1,"role":"A축 1착","n":2,"name":"서화모","comp":68.6,"why":"…","tag":"A축 · AI 2위 · 인코스"}, … 4개 ],
    "combos": { "쌍승":[{"p":"2-4","tag":"양두 주력"},…], "복승":[{"p":"2-4","tag":"주력"},…],
                "삼복승":[…], "삼쌍승":[…] },
    "warn": "⚠ 경고(있을 때만)", "dark_horses": ["3 임혜란 — 모터 연대율 49.0%(2위) · …"],
    "note_ai": "공단 AI 1~3위: …", "note_both": "모터·보트 동시 2위: …",
    "lineup": [ {"n":1,"name":"양원준","cls":"06기/B2/49세/남","w":63,"ai":15.69,"score":3.47,"score_rank":5,
                 "win":5.9,"rate2":11.8,"rate3":41.2,"motor":25.6,"motor_rank":6,"motor_no":"096",
                 "boat":43.3,"boat_rank":3,"boat_no":"002","course":"0.0%/2회","recent8":"3643 1443",
                 "fl":"F0L0","note":"","comp":42.6,"flags":["차선","복병후보"]}, … 6명 ]
  } ]
}
```

- `grade`에 `초집중`이 들어가면(`hot_races`) 초집중 탭, `ars_count > 0`·`upset_mode: true`면 터지는 탭, `online: true`면 온라인 탭.
- 빌더: `work/keirin/kboat_1231/build_board.py` (확정출주표 파서 `parse_decision.py` → `decision_53_2.json`, 원천 `https://www.kboat.or.kr/race/card/decision/2026/53/2`).

## 결과 자동 갱신 메모

`index.html`은 `results.json`을 60초마다 `fetch('./results.json?t=' + Date.now(), {cache:'no-store'})`로 다시 받아 ① 상단 `#resbar`(확정 N/17경주 · 적중 N건 + 🔄 결과 새로고침) ② 각 경주 카드 안 결과표 박스(1·2·3착 보트색 번호 + 선수명 + 쌍승/복승/삼복승/삼쌍승 확정배당 + A축 1착·B축 3착 내·4두 삼복·쌍승·복승·삼복승·삼쌍승 적중 배지)를 그립니다. 미확정 경주는 `⏳ N R 결과 대기`로 표시됩니다.

### `results.json` 스키마 (2026-12-31 미사리 제53회 2일차)

```json
{
 "updated": "2026-12-31T06:38:18+09:00",
 "source": "https://www.kboat.or.kr/race/result/general/popup/txt/2026/53/2",
 "venue": "미사리", "date": "2026-12-31", "round": 53, "day": 2,
 "races": [ {
   "venue": "미사리", "no": 1, "status": "확정",
   "top": [1, 4, 5], "names": ["이 인", "이진우", "신동길"],
   "odds": { "단승": "(1)1.7", "연승": "(1)1.2 (4)1.2", "쌍승": "(1-4)3.1", "복승": "(1-4)1.7",
             "삼복승": "(1-4-5)4.9", "쌍복승": "(1-4-5)9.8", "삼쌍승": "(1-4-5)11.2" }
 } ]
}
```

- 수집: `work/keirin/kboat_1231/fetch_results.py` — KBOAT 텍스트 모드 팝업(`https://www.kboat.or.kr/race/result/general/popup/txt/2026/53/2`)에서 **확정된 경주만** 파싱해 `results.json`을 갱신합니다. (`--tms 53 --day 2`, 기본값)
- `results.json`·`upset_races.json`은 `sw.js`에서 캐시 우회(no-store)로 매번 새로 받습니다. `sw.js`의 `CACHE` 버전은 `ai-signal-keirin-v20261231c`.
