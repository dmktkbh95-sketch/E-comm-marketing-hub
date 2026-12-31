# CSK Marketing Operations 3.0 — 2026-12-30

**보고 상태: READY** · 원천 복구 우선

## Executive Summary
복구 및 원천 정합성 확인이 최우선. Paid 예산 재배분이나 상품 예상 매출액은 데이터 검증 전 실행하지 않음.

### 원천 신뢰도
- paid_cost: stale
- order_mart: stale
- crm: stale
- inventory: connection_error

## 7일 KPI (전주 완결 기간 비교)
상태: **ready**
기간: 2026-12-24 ~ 2026-12-30 / 비교: 2026-12-17 ~ 2026-12-23
- 세션 105,812 · WoW +13.8%
- 주문 1,007 · WoW +0.5%
- 매출 ₩150,366,070 · WoW -17.2%
- 구매 CVR 0.95% · 상대 WoW -11.7%

## 마케팅 캘린더 (기간과 출처 확인)
올해 2026-12-24 ~ 2026-12-30: not_connected
전년 동요일 대응 기간 2025-12-25 ~ 2025-12-31: available
### 전년 확인 활동
- 2025-12-15 [event] Holiday Gift 추천 기획전 · W50 · 8p
- 2025-12-18 [event] 방한용품 연합전 · W51 · 8p
- 2025-12-29 [message] (광고) 컬럼비아 악세서리 추천! · 트래픽현황 2026 · 2025 비교기준 75행

## 상품/PDP 개선 검토
- [MEASUREMENT_QA] Cassian Yavin 4 Jacket (C74XM8790206) · PDP 3,671 · Cart 0.03% · 구매 이벤트와 어드민 상품코드 일치 여부 검증 필요
- [MEASUREMENT_QA] Bugaboo Light Interchange Jacket (C73PG2065465) · PDP 801 · Cart 0.12% · 구매 이벤트와 어드민 상품코드 일치 여부 검증 필요
- [CRO_HYPOTHESIS] M`s Cow Mountain 2L Jacket (C71YM3502494) · PDP 326 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] TRANS TREKKER OUTDRY WIDE (C75YE4769271) · PDP 310 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] Castle Rock 25L Backpack II (C76PU8662191) · PDP 295 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] 365 TREK 2L Rain Jacket (C73YM3593125) · PDP 282 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] M’s Adventure 365 Softshell Jacket (C73YM5599735) · PDP 255 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] Superior Summit Grid Full Zip M (C73AE2740278) · PDP 246 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전

## 경쟁사 가격 참고 (동일 SKU 비교 불가)
수집 상태: reference_fresh
브랜드 평균 가격은 상품 구성·시즌·판매처가 달라 동일 SKU의 가격 차이를 증명하지 않음
- DISCOVERY: 수집상품 5,763, 표기 평균가 ₩61,049, 할인 상품 비율 46.4% (수집일 2026-12-30, recent)
- NEW_BALANCE: 수집상품 5,308, 표기 평균가 ₩113,699, 할인 상품 비율 1.8% (수집일 2026-12-30, recent)
- THE_NORTH_FACE: 수집상품 3,631, 표기 평균가 ₩144,729, 할인 상품 비율 0.0% (수집일 2026-12-30, recent)
- NEPA: 수집상품 3,457, 표기 평균가 ₩91,735, 할인 상품 비율 0.0% (수집일 2026-12-31, recent)
- MILLET: 수집상품 2,394, 표기 평균가 ₩118,281, 할인 상품 비율 92.5% (수집일 2026-12-31, recent)
- COLUMBIA: 수집상품 1,658, 표기 평균가 ₩132,232, 할인 상품 비율 0.0% (수집일 2026-12-30, recent)
- ARCTERYX: 수집상품 677, 표기 평균가 ₩220,000, 할인 상품 비율 0.0% (수집일 2026-12-31, recent)

## 신상품 7·14·30일
상태: launch_registry_missing
승인된 신상품 출시일·상품코드 원본 미등록

## 광고 소재 피로도
상태: not_connected
Meta/Google 소재별 14일 노출·클릭 원본 미연결

## 크리에이터 크루 릴스/피드
상태: not_connected
크리에이터별 원본 인사이트 비공개/미연결. 실제와 추정 성과를 섞지 않음

## 데이터 복구·담당 부서 액션
- **PAID_COST_FRESHNESS** [매체 담당/대행사]: 광고비 상태 stale, 최종 비용일 2026-04-06. 광고 매체별 원천 export/API 인증·적재 스케줄 복구, 일별 합계·통화/세금/캠페인 코드 대조
- **WAREHOUSE_ETL_FRESHNESS** [데이터 엔지니어]: 주문 마트 stale, CRM stale. 원천/대상 수정시각·ETL 로그·삭제/덮어쓰기 모드 검토 후 증분 동기화 및 어드민 주문건수 대조
- **MSSQL_STOCK_ACCESS** [인프라/DBA]: MSSQL 재고 접근 상태 connection_error. GitHub Actions 러너에서 허용 IP/VPN/DB 포트 1433과 읽기 전용 연결 진단

## CRM/캠페인 증분효과
상태: awaiting_private_aggregates
A/B 홀드아웃 원천 미연결. 순증분 매출·유의성 수치 생성하지 않음

## 데이터 제약
- 2025 confirmed activity is not evidence of incremental sales
- no current 2026 calendar records does not mean zero actual activity
- current stock is not historical inventory
- campaign control-group incremental results require protected source
