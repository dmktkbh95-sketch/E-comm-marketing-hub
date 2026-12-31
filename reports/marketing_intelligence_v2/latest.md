# CSK Marketing Intelligence 2.0 — 2026-12-30

데이터 상태: **READY**

## 주요 지표
- 세션: 18,345 | 전주 +54.2% | 전년 +51.5%
- 주문: 139 | 전주 +4.5% | 전년 -12.0%
- 매출: 21,687,440 | 전주 +25.7% | 전년 -3.1%
- 구매 CVR: 0 | 전주 -32.2% | 전년 -41.9%

## QA
- ADMIN_UNAVAILABLE (info): 어드민 실적이 0으로 내려왔습니다. 실제 매출 0으로 단정하지 않습니다.

## PDP 상품 분석 (ready)
- PDP 상품 분석 종료일 2026-12-31은 Daily Digest 기준일 2026-12-30과 다름. 별도 30일 관측으로만 사용하며 당일 매출 감소의 원인으로 단정하지 않음
- 상품 퍼널 지표는 30일 GA4 상품별 세션 기준. 재고/광고 원인 및 매출 하락 기여도를 직접 증명하지 않음
- C74XM8790206 Cassian Yavin 4 Jacket: 3,671 세션 · ATC 0.0% · 구매 0.0%
- C73PG2065465 Bugaboo Light Interchange Jacket: 801 세션 · ATC 0.1% · 구매 0.0%
- C71YM3502494 M`s Cow Mountain 2L Jacket: 326 세션 · ATC 0.0% · 구매 0.0%
- C75YE4769271 TRANS TREKKER OUTDRY WIDE: 310 세션 · ATC 0.0% · 구매 0.0%
- C76PU8662191 Castle Rock 25L Backpack II: 295 세션 · ATC 0.0% · 구매 0.0%
- C73YM3593125 365 TREK 2L Rain Jacket: 282 세션 · ATC 0.0% · 구매 0.0%
- C73YM5599735 M’s Adventure 365 Softshell Jacket: 255 세션 · ATC 0.0% · 구매 0.0%
- C73AE2740278 Superior Summit Grid Full Zip M: 246 세션 · ATC 0.0% · 구매 0.0%

## 광고 대행사 점검 (traffic_only)
- PMax: 최근 7일 캠페인별 비용·전환가치·주문·상품군·검색어/브랜드 유입 비중을 확인하고, Demand Gen/GDN과 별도 집계되는지 점검해 주세요.
- Criteo: 리타겟팅 대상·빈도·클릭 후 구매·뷰스루 기여와 GA4 세션/주문 차이를 구분해 공유해 주세요.
- Meta: 신규회원 확보 캠페인의 가입 이후 장바구니·구매 전환을 캠페인/타깃별로 구분해 점검해 주세요.

## CRM (not_connected)
- 가입 후 30일 미구매: 가입일이 30일 이상 경과했으며 유효 주문 0건
- 첫 구매 후 60일 재구매 없음: 유효 구매 정확히 1회, 구매 이후 60일 이상
- 최근 관심 상품 반복 조회·미구매: 최근 30일 동일 상품 PDP 반복 조회 및 장바구니, 해당 상품 구매 없음

## 원천 연결과 신선도
- 광고 비용: stale / 마지막 적재 2026-04-06
- 상품 어드민: stale
- 실재고: connection_error (완전한 재고 원본인지 별도 확인)
- CRM 원본: stale

## 실행 전후 관측 (인과효과 아님)
- 등록된 개선 실험 없음

## 미해결 액션
- [OPEN] P0 · DATA · MSSQL 실재고 조회 접근 문제 해결 (최근 관측 2026-12-30; 담당 인프라/DBA 담당)
- [OPEN] P0 · PAID · 광고비 원본 자동 수집 재개 (최근 관측 2026-12-30; 담당 퍼포먼스 대행사/매체 담당)
- [OPEN] P0 · DATA · Bugaboo Light Interchange Jacket 상품별 이벤트 정합성 검증 (최근 관측 2026-12-30; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · Cassian Yavin 4 Jacket 상품별 이벤트 정합성 검증 (최근 관측 2026-12-30; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · MSSQL → BigQuery 주문·CRM 적재 갱신 (최근 관측 2026-12-30; 담당 데이터 엔지니어/BigQuery 담당)
- [OPEN] P1 · PRODUCT · M`s Cow Mountain 2L Jacket 상세페이지 개선 검토 (최근 관측 2026-12-30; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · TRANS TREKKER OUTDRY WIDE 상세페이지 개선 검토 (최근 관측 2026-12-30; 담당 이커머스/MD)
- [OPEN] P2 · CRM · CRM 세그먼트 집계 연동 (최근 관측 2026-12-30; 담당 CRM/데이터 담당)
- [OPEN] P0 · PAID · 대행사 채널 귀속 데이터 우선 점검 (최근 관측 2026-12-29; 담당 데이터/퍼포먼스 대행사)
- [OPEN] P0 · DATA · 채널별 성과 분석 보류 (최근 관측 2026-12-29; 담당 데이터/GA4 담당)
- [OPEN] P0 · DATA · PDP 일별 조회 데이터 복구 (최근 관측 2026-11-14; 담당 데이터/BigQuery 담당)
- [OPEN] P0 · DATA · MT.Hood™ Long Down Jacket 상품별 이벤트 정합성 검증 (최근 관측 2026-12-21; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · CSC1938 Dually Mountain Outerchange 상품별 이벤트 정합성 검증 (최근 관측 2026-11-18; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · Amaze Puff Hooded Jacket 상품별 이벤트 정합성 검증 (최근 관측 2026-12-06; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · Captain Cassian Jedha Parka 10Y 상품별 이벤트 정합성 검증 (최근 관측 2026-12-15; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · Cassian Ring of Kafrene Jacket 상품별 이벤트 정합성 검증 (최근 관측 2026-12-15; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · Cassian Long Sleeve Shirt 상품별 이벤트 정합성 검증 (최근 관측 2026-12-25; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · Cassian Pullover 상품별 이벤트 정합성 검증 (최근 관측 2026-12-29; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · M`s MT.Hood Down Jacket 상품별 이벤트 정합성 검증 (최근 관측 2026-11-21; 담당 데이터/이커머스)
- [OPEN] P0 · DATA · HAZY JOURNEY II WATERPROOF 상품별 이벤트 정합성 검증 (최근 관측 2026-12-19; 담당 데이터/이커머스)
- [OPEN] P1 · COMMERCE · 유입 대비 구매 전환 급락 (최근 관측 2026-12-29; 담당 이커머스/분석 담당)
- [OPEN] P1 · PRODUCT · Cassiar Pro ODX Shell 상세페이지 개선 검토 (최근 관측 2026-12-06; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · ROC Wide Leg Pant 상세페이지 개선 검토 (최근 관측 2026-11-25; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · Sauvie Sky Quad Parka IC Jacket 상세페이지 개선 검토 (최근 관측 2026-12-06; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · W’s Adventure 365 Omni-tech Down Jacket 상세페이지 개선 검토 (최근 관측 2026-12-27; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · PFG PRO SPORT BOOT 상세페이지 개선 검토 (최근 관측 2026-12-16; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · SNOWTROT PEAK ODX 상세페이지 개선 검토 (최근 관측 2026-11-15; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · Birdree Lite Drawstring Backpack 상세페이지 개선 검토 (최근 관측 2026-11-22; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · Birdree Lite Drawstring Backpack 상세페이지 개선 검토 (최근 관측 2026-11-24; 담당 이커머스/MD)
- [OPEN] P1 · PRODUCT · Castle Rock 25L Backpack II 상세페이지 개선 검토 (최근 관측 2026-12-28; 담당 이커머스/MD)
- [OPEN] P2 · COMMERCE · 주문당 매출 감소 (최근 관측 2026-12-24; 담당 이커머스/MD)

원천과 제약: 인과 설명은 가설, 기간이 다른 상품 데이터는 당일 증감 원인에 사용하지 않음
