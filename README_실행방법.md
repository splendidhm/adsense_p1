# WebTools Hub - 실행 방법

## 🚀 빠른 시작

### 1. 의존성 설치
```bash
pip install flask requests
```

### 2. 통합 실행 (권장)
```bash
python run_webtools.py
```

### 3. 개별 실행
각 도구를 개별적으로 실행할 수 있습니다:

```bash
# 환율 차익계산기
python forex_calculator.py

# ETF/주식 투자수익 관리
python investment_tracker.py

# 적립식 투자수익 관리
python dca_tracker.py

# 고급 가계부
python smart_ledger.py

# 통합 관리 서버
python main_server.py
```

## 🌐 접속 URL

- **통합 관리 서버**: http://localhost:5004
- **환율 차익계산기**: http://localhost:5000
- **ETF/주식 투자수익 관리**: http://localhost:5001
- **적립식 투자수익 관리**: http://localhost:5002
- **고급 가계부**: http://localhost:5003

## 📋 제공 도구

### 1. 환율 차익계산기
- 달러/한화 환율 차익거래 수익 계산
- 매수/매도 가격과 환율 입력
- 수익률 자동 계산

### 2. ETF/주식 투자수익 관리
- 여러 종목의 투자 수익 관리
- 포트폴리오 성과 분석
- 실시간 수익률 추적

### 3. 적립식 투자수익 관리
- 정기 투자의 수익 관리
- 평균 매수가 계산
- 투자 타임라인 제공

### 4. 고급 가계부
- 수입/지출 관리
- 카테고리별 분석
- 월별 트렌드 차트

## 🔧 API 사용법

모든 도구는 REST API를 제공합니다:

```bash
# 서비스 상태 확인
curl http://localhost:5000/health

# 데이터 조회
curl http://localhost:5001/api/investments

# 데이터 추가
curl -X POST http://localhost:5002/api/investments \
  -H "Content-Type: application/json" \
  -d '{"investment_date": "2024-01-01", "amount_invested": 1000, "price_at_investment": 150, "current_price": 160}'
```

## ⚠️ 주의사항

1. **데이터 보존**: 현재는 메모리에만 데이터가 저장되므로 서비스를 재시작하면 데이터가 초기화됩니다.
2. **포트 충돌**: 다른 프로그램이 같은 포트를 사용하고 있다면 포트를 변경해야 합니다.
3. **방화벽**: 로컬 네트워크에서 접근하려면 방화벽 설정을 확인하세요.

## 🛠️ 문제 해결

### 서비스가 시작되지 않는 경우
1. 포트가 이미 사용 중인지 확인
2. Python 버전 확인 (3.7 이상 권장)
3. 의존성 모듈 설치 확인

### 데이터가 저장되지 않는 경우
현재 버전은 메모리 저장만 지원합니다. 데이터를 영구 저장하려면 데이터베이스 연동이 필요합니다.

## 📞 지원

문제가 발생하면 다음을 확인해주세요:
1. Python 버전 (3.7 이상)
2. 필요한 모듈 설치 여부
3. 포트 사용 가능 여부
4. 방화벽 설정

---

**WebTools Hub** - 실생활에 유용한 웹 도구들을 무료로 제공합니다.
