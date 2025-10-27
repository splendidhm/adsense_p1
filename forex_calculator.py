#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
환율 차익계산기 (Forex Calculator)
달러/한화 환율을 이용한 차익거래 수익 계산기

Author: WebTools Hub
Version: 1.0
"""

from flask import Flask, render_template_string, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

# HTML 템플릿
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>환율 차익계산기 - WebTools Hub</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        .container {
            padding-top: 2rem;
        }
        .card {
            border: none;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            backdrop-filter: blur(10px);
            background: rgba(255,255,255,0.95);
        }
        .card-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 15px 15px 0 0 !important;
            padding: 1.5rem;
        }
        .form-control {
            border-radius: 10px;
            border: 2px solid #e9ecef;
            padding: 0.75rem;
            transition: all 0.3s ease;
        }
        .form-control:focus {
            border-color: #667eea;
            box-shadow: 0 0 0 0.2rem rgba(102, 126, 234, 0.25);
        }
        .btn-primary {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: none;
            border-radius: 10px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        .result-card {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            border-radius: 15px;
            padding: 1.5rem;
            margin-top: 1rem;
        }
        .result-card.loss {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        }
        .result-value {
            font-size: 2rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }
        .result-label {
            font-size: 0.9rem;
            opacity: 0.9;
        }
        .alert {
            border-radius: 10px;
            border: none;
        }
        .input-group-text {
            background: #f8f9fa;
            border: 2px solid #e9ecef;
            border-radius: 10px 0 0 10px;
        }
        .form-control {
            border-radius: 0 10px 10px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="row justify-content-center">
            <div class="col-md-8 col-lg-6">
                <div class="card">
                    <div class="card-header text-center">
                        <h2><i class="fas fa-exchange-alt me-2"></i>환율 차익계산기</h2>
                        <p class="mb-0">달러/한화 환율 차익거래 수익 계산</p>
                    </div>
                    <div class="card-body">
                        <form method="POST" id="forexForm">
                            <div class="mb-3">
                                <label for="buy_price" class="form-label">
                                    <i class="fas fa-shopping-cart me-1"></i>매수 가격 (KRW)
                                </label>
                                <div class="input-group">
                                    <span class="input-group-text">₩</span>
                                    <input type="number" class="form-control" id="buy_price" name="buy_price" 
                                           placeholder="예: 1,300,000" step="0.01" required>
                                </div>
                            </div>
                            
                            <div class="mb-3">
                                <label for="sell_price" class="form-label">
                                    <i class="fas fa-dollar-sign me-1"></i>매도 가격 (USD)
                                </label>
                                <div class="input-group">
                                    <span class="input-group-text">$</span>
                                    <input type="number" class="form-control" id="sell_price" name="sell_price" 
                                           placeholder="예: 1,000" step="0.01" required>
                                </div>
                            </div>
                            
                            <div class="mb-3">
                                <label for="exchange_rate" class="form-label">
                                    <i class="fas fa-chart-line me-1"></i>환율 (USD/KRW)
                                </label>
                                <div class="input-group">
                                    <span class="input-group-text">₩</span>
                                    <input type="number" class="form-control" id="exchange_rate" name="exchange_rate" 
                                           placeholder="예: 1,300" step="0.01" required>
                                </div>
                            </div>
                            
                            <div class="d-grid">
                                <button type="submit" class="btn btn-primary btn-lg">
                                    <i class="fas fa-calculator me-2"></i>수익 계산하기
                                </button>
                            </div>
                        </form>
                        
                        {% if result %}
                        <div class="result-card {{ 'loss' if result.profit_krw < 0 else '' }}">
                            <div class="row text-center">
                                <div class="col-md-6 mb-3">
                                    <div class="result-value">
                                        {{ "{:,.0f}".format(result.profit_krw) }}원
                                    </div>
                                    <div class="result-label">수익/손실 (KRW)</div>
                                </div>
                                <div class="col-md-6 mb-3">
                                    <div class="result-value">
                                        {{ "{:.2f}".format(result.profit_rate) }}%
                                    </div>
                                    <div class="result-label">수익률</div>
                                </div>
                            </div>
                            
                            <div class="row mt-3">
                                <div class="col-md-4 text-center">
                                    <small>총 매수금액</small><br>
                                    <strong>{{ "{:,.0f}".format(result.total_buy_krw) }}원</strong>
                                </div>
                                <div class="col-md-4 text-center">
                                    <small>총 매도금액</small><br>
                                    <strong>{{ "{:,.0f}".format(result.total_sell_krw) }}원</strong>
                                </div>
                                <div class="col-md-4 text-center">
                                    <small>환율</small><br>
                                    <strong>{{ "{:,.0f}".format(result.exchange_rate) }}원</strong>
                                </div>
                            </div>
                        </div>
                        {% endif %}
                        
                        {% if error %}
                        <div class="alert alert-danger mt-3">
                            <i class="fas fa-exclamation-triangle me-2"></i>{{ error }}
                        </div>
                        {% endif %}
                    </div>
                </div>
                
                <div class="card mt-4">
                    <div class="card-body">
                        <h5><i class="fas fa-info-circle me-2"></i>사용 방법</h5>
                        <ol class="mb-0">
                            <li><strong>매수 가격</strong>: 달러를 매수할 때 지불한 원화 금액을 입력하세요.</li>
                            <li><strong>매도 가격</strong>: 달러를 매도할 때 받은 달러 금액을 입력하세요.</li>
                            <li><strong>환율</strong>: 매도 시점의 달러/원화 환율을 입력하세요.</li>
                            <li>수익/손실과 수익률이 자동으로 계산됩니다.</li>
                        </ol>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        // 숫자 포맷팅
        document.querySelectorAll('input[type="number"]').forEach(input => {
            input.addEventListener('input', function() {
                if (this.value) {
                    this.value = parseFloat(this.value).toFixed(2);
                }
            });
        });
        
        // 폼 제출 시 로딩 표시
        document.getElementById('forexForm').addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>계산 중...';
            submitBtn.disabled = true;
        });
    </script>
</body>
</html>
"""

def calculate_forex_profit(buy_price_krw, sell_price_usd, exchange_rate):
    """
    환율 차익거래 수익 계산
    
    Args:
        buy_price_krw (float): 매수 가격 (원화)
        sell_price_usd (float): 매도 가격 (달러)
        exchange_rate (float): 환율 (달러/원화)
    
    Returns:
        dict: 계산 결과
    """
    try:
        # 매도 시점의 원화 금액
        total_sell_krw = sell_price_usd * exchange_rate
        
        # 수익/손실 계산
        profit_krw = total_sell_krw - buy_price_krw
        
        # 수익률 계산
        profit_rate = (profit_krw / buy_price_krw) * 100 if buy_price_krw > 0 else 0
        
        return {
            'total_buy_krw': buy_price_krw,
            'total_sell_krw': total_sell_krw,
            'profit_krw': profit_krw,
            'profit_rate': profit_rate,
            'exchange_rate': exchange_rate
        }
    except Exception as e:
        raise ValueError(f"계산 중 오류가 발생했습니다: {str(e)}")

@app.route('/', methods=['GET', 'POST'])
def index():
    """메인 페이지"""
    result = None
    error = None
    
    if request.method == 'POST':
        try:
            # 폼 데이터 가져오기
            buy_price = float(request.form.get('buy_price', 0))
            sell_price = float(request.form.get('sell_price', 0))
            exchange_rate = float(request.form.get('exchange_rate', 0))
            
            # 입력값 검증
            if buy_price <= 0:
                raise ValueError("매수 가격은 0보다 커야 합니다.")
            if sell_price <= 0:
                raise ValueError("매도 가격은 0보다 커야 합니다.")
            if exchange_rate <= 0:
                raise ValueError("환율은 0보다 커야 합니다.")
            
            # 수익 계산
            result = calculate_forex_profit(buy_price, sell_price, exchange_rate)
            
        except ValueError as e:
            error = str(e)
        except Exception as e:
            error = f"예상치 못한 오류가 발생했습니다: {str(e)}"
    
    return render_template_string(HTML_TEMPLATE, result=result, error=error)

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """API 엔드포인트"""
    try:
        data = request.get_json()
        
        buy_price = float(data.get('buy_price', 0))
        sell_price = float(data.get('sell_price', 0))
        exchange_rate = float(data.get('exchange_rate', 0))
        
        # 입력값 검증
        if buy_price <= 0 or sell_price <= 0 or exchange_rate <= 0:
            return jsonify({'error': '모든 값은 0보다 커야 합니다.'}), 400
        
        # 수익 계산
        result = calculate_forex_profit(buy_price, sell_price, exchange_rate)
        
        return jsonify({
            'success': True,
            'result': result,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """헬스 체크 엔드포인트"""
    return jsonify({
        'status': 'healthy',
        'service': 'Forex Calculator',
        'version': '1.0',
        'timestamp': datetime.now().isoformat()
    })

def test_forex_calculator():
    """오프라인 테스트 함수"""
    print("\n" + "="*60)
    print("환율 차익계산기 오프라인 테스트")
    print("="*60)
    
    # 테스트 케이스들
    test_cases = [
        {
            "name": "수익 케이스",
            "buy_price": 1300000,  # 130만원으로 달러 매수
            "sell_price": 1000,    # 1000달러 매도
            "exchange_rate": 1350  # 1350원/달러로 매도
        },
        {
            "name": "손실 케이스", 
            "buy_price": 1300000,  # 130만원으로 달러 매수
            "sell_price": 1000,    # 1000달러 매도
            "exchange_rate": 1250  # 1250원/달러로 매도
        },
        {
            "name": "대용량 거래",
            "buy_price": 13000000, # 1300만원으로 달러 매수
            "sell_price": 10000,   # 10000달러 매도
            "exchange_rate": 1320  # 1320원/달러로 매도
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n테스트 케이스 {i}: {test_case['name']}")
        print("-" * 40)
        
        try:
            result = calculate_forex_profit(
                test_case['buy_price'],
                test_case['sell_price'], 
                test_case['exchange_rate']
            )
            
            print(f"매수금액: {result['total_buy_krw']:,.0f}원")
            print(f"매도금액: {result['total_sell_krw']:,.0f}원")
            print(f"수익/손실: {result['profit_krw']:,.0f}원")
            print(f"수익률: {result['profit_rate']:.2f}%")
            print(f"환율: {result['exchange_rate']:,.0f}원/달러")
            
            if result['profit_krw'] > 0:
                print("수익 발생!")
            elif result['profit_krw'] < 0:
                print("손실 발생!")
            else:
                print("손익 없음!")
                
        except Exception as e:
            print(f"테스트 실패: {str(e)}")
    
    print("\n" + "="*60)
    print("오프라인 테스트 완료!")
    print("="*60)
    
    # 인터랙티브 테스트
    print("\n인터랙티브 테스트 모드")
    print("직접 값을 입력하여 테스트해보세요!")
    print("(종료하려면 'quit' 입력)")
    
    while True:
        try:
            print("\n" + "-"*40)
            user_input = input("테스트를 계속하시겠습니까? (y/n): ").lower()
            
            if user_input in ['n', 'no', 'quit', 'exit']:
                break
                
            if user_input in ['y', 'yes', '']:
                print("\n환율 차익거래 계산기")
                
                buy_price = float(input("매수 가격 (KRW): "))
                sell_price = float(input("매도 가격 (USD): "))
                exchange_rate = float(input("환율 (USD/KRW): "))
                
                result = calculate_forex_profit(buy_price, sell_price, exchange_rate)
                
                print(f"\n계산 결과:")
                print(f"매수금액: {result['total_buy_krw']:,.0f}원")
                print(f"매도금액: {result['total_sell_krw']:,.0f}원")
                print(f"수익/손실: {result['profit_krw']:,.0f}원")
                print(f"수익률: {result['profit_rate']:.2f}%")
                
                if result['profit_krw'] > 0:
                    print("수익 발생!")
                elif result['profit_krw'] < 0:
                    print("손실 발생!")
                else:
                    print("손익 없음!")
                    
        except ValueError:
            print("올바른 숫자를 입력해주세요.")
        except KeyboardInterrupt:
            print("\n\n테스트를 종료합니다.")
            break
        except Exception as e:
            print(f"오류 발생: {str(e)}")
    
    print("\n환율 차익계산기 테스트 완료!")

if __name__ == '__main__':
    print("환율 차익계산기 서버 시작 중...")
    print("서비스: 달러/한화 환율 차익거래 수익 계산")
    print("접속: http://localhost:5000")
    print("API: http://localhost:5000/api/calculate")
    print("헬스체크: http://localhost:5000/health")
    print("-" * 50)
    
    # 오프라인 테스트 모드
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        print("오프라인 테스트 모드 실행 중...")
        test_forex_calculator()
    else:
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True,
            threaded=True
        )
