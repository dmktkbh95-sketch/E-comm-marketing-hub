# CSK Marketing Operations 3.0 — 2026-12-16

**보고 상태: PARTIAL** · 원천 복구 우선

## Executive Summary
복구 및 원천 정합성 확인이 최우선. Paid 예산 재배분이나 상품 예상 매출액은 데이터 검증 전 실행하지 않음.

### 원천 신뢰도
- paid_cost: stale
- order_mart: stale
- crm: stale
- inventory: connection_error

## 7일 KPI (전주 완결 기간 비교)
상태: **incomplete**
기간: 2026-12-10 ~ 2026-12-16 / 비교: 2026-12-03 ~ 2026-12-09
- 7일 중 일별 KPI 누락/이상 존재. 기간 합계를 만들지 않음
- 현재 기간 누락일: 2026-12-10, 2026-12-11, 2026-12-12, 2026-12-13
- 비교 기간 누락일: 2026-12-06, 2026-12-08, 2026-12-09

## 마케팅 캘린더 (기간과 출처 확인)
올해 2026-12-10 ~ 2026-12-16: not_connected
전년 동요일 대응 기간 2025-12-11 ~ 2025-12-17: available
### 전년 확인 활동
- 2025-12-11 [message] 윈터 시즌오프 · 트래픽현황 2026 · 2025 비교기준 61행
- 2025-12-12 [message] (광고) 컬럼비아 스타워즈 The endor™ collection OPEN! · 트래픽현황 2026 · 2025 비교기준 73행
- 2025-12-12 [event] Star Wars 컬렉션 론칭 · W50 · 4p, 13p
- 2025-12-12 [message] 스타워즈 ENDOR COLLECTION · 트래픽현황 2026 · 2025 비교기준 60행
- 2025-12-12 [message] 카카오 · Star Wars Collection · W50 · 3p
- 2025-12-13 [message] LMS · Winter Season Off · W50 · 3p
- 2025-12-15 [message] (광고) 연말 선물 고민 끝! 최대 55% 할인 & 무료반품까지 · 트래픽현황 2026 · 2025 비교기준 74행
- 2025-12-15 [event] Holiday Gift 추천 기획전 · W50 · 8p
- 2025-12-15 [message] LMS · Holiday Gift · W51 · 3p
- 2025-12-15 [message] 홀리데이 · 트래픽현황 2026 · 2025 비교기준 62행

## 상품/PDP 개선 검토
- [MEASUREMENT_QA] Cassian Yavin 4 Jacket (C74XM8790206) · PDP 898 · Cart 0.00% · 구매 이벤트와 어드민 상품코드 일치 여부 검증 필요
- [MEASUREMENT_QA] HAZY JOURNEY II WATERPROOF (C75YU0154191) · PDP 852 · Cart 0.12% · 구매 이벤트와 어드민 상품코드 일치 여부 검증 필요
- [MEASUREMENT_QA] Cassian Pullover (C74XM9937093) · PDP 643 · Cart 0.00% · 구매 이벤트와 어드민 상품코드 일치 여부 검증 필요
- [CRO_HYPOTHESIS] PFG PRO SPORT BOOT (C75BM1935063) · PDP 446 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] Cassian Long Sleeve Shirt (C74XM8060117) · PDP 436 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] Superior Summit Grid Full Zip M (C73AE2740278) · PDP 240 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] ROC Wide Leg Pant (C73AR3742011) · PDP 183 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전
- [CRO_HYPOTHESIS] Clearmont Heights Rain Jacket (C71XR6553525) · PDP 176 · Cart 0.00% · PDP→Cart 이탈 후보. 유입 매체·재고·상세페이지 요인 검증 전

## 경쟁사 가격 참고 (동일 SKU 비교 불가)
수집 상태: reference_fresh
브랜드 평균 가격은 상품 구성·시즌·판매처가 달라 동일 SKU의 가격 차이를 증명하지 않음
- DISCOVERY: 수집상품 5,743, 표기 평균가 ₩60,979, 할인 상품 비율 46.2% (수집일 2026-12-16, recent)
- NEW_BALANCE: 수집상품 5,308, 표기 평균가 ₩113,699, 할인 상품 비율 1.8% (수집일 2026-12-16, recent)
- THE_NORTH_FACE: 수집상품 3,631, 표기 평균가 ₩144,729, 할인 상품 비율 0.0% (수집일 2026-12-16, recent)
- NEPA: 수집상품 3,306, 표기 평균가 ₩91,953, 할인 상품 비율 0.0% (수집일 2026-12-16, recent)
- MILLET: 수집상품 2,353, 표기 평균가 ₩117,670, 할인 상품 비율 92.4% (수집일 2026-12-16, recent)
- COLUMBIA: 수집상품 1,644, 표기 평균가 ₩132,520, 할인 상품 비율 0.0% (수집일 2026-12-16, recent)
- ARCTERYX: 수집상품 676, 표기 평균가 ₩220,000, 할인 상품 비율 0.0% (수집일 2026-12-16, recent)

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
- **CHANNEL_QA** [GA4/BigQuery 담당]: 채널 합산과 전체 세션 불일치, ETC 귀속 오류. 동일 세션 키/기간/귀속 규칙으로 재집계 후 ETC·Paid·Organic 중복 제거 확인

## CRM/캠페인 증분효과
상태: awaiting_private_aggregates
A/B 홀드아웃 원천 미연결. 순증분 매출·유의성 수치 생성하지 않음

## 데이터 제약
- 2025 confirmed activity is not evidence of incremental sales
- no current 2026 calendar records does not mean zero actual activity
- current stock is not historical inventory
- campaign control-group incremental results require protected source
