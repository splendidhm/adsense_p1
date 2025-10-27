#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ETF/주식 투자수익 관리 프로그램 (Investment Tracker)
여러 종목의 투자 수익을 관리하고 분석하는 웹 애플리케이션

Author: WebTools Hub
Version: 1.0
"""

from flask import Flask, render_template_string, request, jsonify
import json
from datetime import datetime
from collections import defaultdict

app = Flask(__name__)

# HTML 템플릿
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>투자수익 관리 - WebTools Hub</title>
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
            margin-bottom: 2rem;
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
        .btn-success {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            border: none;
            border-radius: 10px;
        }
        .btn-danger {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            border: none;
            border-radius: 10px;
        }
        .summary-card {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            border-radius: 15px;
            padding: 1.5rem;
            margin-bottom: 1rem;
        }
        .summary-card.loss {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        }
        .summary-value {
            font-size: 2rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }
        .summary-label {
            font-size: 0.9rem;
            opacity: 0.9;
        }
        .table {
            border-radius: 10px;
            overflow: hidden;
        }
        .table thead th {
            background: #f8f9fa;
            border: none;
            font-weight: 600;
            color: #495057;
        }
        .table tbody td {
            border: none;
            vertical-align: middle;
        }
        .profit-positive {
            color: #10b981;
            font-weight: bold;
        }
        .profit-negative {
            color: #ef4444;
            font-weight: bold;
        }
        .ticker-badge {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-weight: 600;
            font-size: 0.8rem;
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
        .chart-container {
            height: 300px;
            margin: 1rem 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-header text-center">
                        <h2><i class="fas fa-chart-line me-2"></i>ETF/주식 투자수익 관리</h2>
                        <p class="mb-0">여러 종목의 투자 수익을 한눈에 관리하세요</p>
                    </div>
                    <div class="card-body">
                        <form method="POST" id="investmentForm">
                            <div class="row">
                                <div class="col-md-3 mb-3">
                                    <label for="ticker" class="form-label">
                                        <i class="fas fa-tag me-1"></i>종목명
                                    </label>
                                    <input type="text" class="form-control" id="ticker" name="ticker" 
                                           placeholder="예: AAPL, SPY" required>
                                </div>
                                <div class="col-md-3 mb-3">
                                    <label for="buy_price" class="form-label">
                                        <i class="fas fa-shopping-cart me-1"></i>매수가
                                    </label>
                                    <div class="input-group">
                                        <span class="input-group-text">$</span>
                                        <input type="number" class="form-control" id="buy_price" name="buy_price" 
                                               placeholder="예: 150.00" step="0.01" required>
                                    </div>
                                </div>
                                <div class="col-md-3 mb-3">
                                    <label for="quantity" class="form-label">
                                        <i class="fas fa-layer-group me-1"></i>수량
                                    </label>
                                    <input type="number" class="form-control" id="quantity" name="quantity" 
                                           placeholder="예: 10" step="1" min="1" required>
                                </div>
                                <div class="col-md-3 mb-3">
                                    <label for="current_price" class="form-label">
                                        <i class="fas fa-chart-line me-1"></i>현재가
                                    </label>
                                    <div class="input-group">
                                        <span class="input-group-text">$</span>
                                        <input type="number" class="form-control" id="current_price" name="current_price" 
                                               placeholder="예: 160.00" step="0.01" required>
                                    </div>
                                </div>
                            </div>
                            
                            <div class="d-grid">
                                <button type="submit" class="btn btn-primary btn-lg">
                                    <i class="fas fa-plus me-2"></i>투자 추가
                                </button>
                            </div>
                        </form>
                        
                        {% if error %}
                        <div class="alert alert-danger mt-3">
                            <i class="fas fa-exclamation-triangle me-2"></i>{{ error }}
                        </div>
                        {% endif %}
                    </div>
                </div>
                
                {% if investments %}
                <!-- 투자 요약 -->
                <div class="row">
                    <div class="col-md-3 mb-3">
                        <div class="summary-card">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.total_invested) }}</div>
                            <div class="summary-label">총 투자금액 ($)</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.current_value) }}</div>
                            <div class="summary-label">현재 평가금액 ($)</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card {{ 'loss' if summary.total_profit < 0 else '' }}">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.total_profit) }}</div>
                            <div class="summary-label">총 수익/손실 ($)</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card {{ 'loss' if summary.total_profit_rate < 0 else '' }}">
                            <div class="summary-value">{{ "{:.2f}".format(summary.total_profit_rate) }}%</div>
                            <div class="summary-label">총 수익률</div>
                        </div>
                    </div>
                </div>
                
                <!-- 투자 목록 -->
                <div class="card">
                    <div class="card-header">
                        <h4><i class="fas fa-list me-2"></i>투자 목록</h4>
                    </div>
                    <div class="card-body">
                        <div class="table-responsive">
                            <table class="table table-hover">
                                <thead>
                                    <tr>
                                        <th>종목</th>
                                        <th>매수가</th>
                                        <th>수량</th>
                                        <th>현재가</th>
                                        <th>투자금액</th>
                                        <th>현재가치</th>
                                        <th>수익/손실</th>
                                        <th>수익률</th>
                                        <th>액션</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {% for investment in investments %}
                                    <tr>
                                        <td>
                                            <span class="ticker-badge">{{ investment.ticker }}</span>
                                        </td>
                                        <td>${{ "{:.2f}".format(investment.buy_price) }}</td>
                                        <td>{{ investment.quantity }}</td>
                                        <td>${{ "{:.2f}".format(investment.current_price) }}</td>
                                        <td>${{ "{:,.2f}".format(investment.total_invested) }}</td>
                                        <td>${{ "{:,.2f}".format(investment.current_value) }}</td>
                                        <td class="{{ 'profit-positive' if investment.profit >= 0 else 'profit-negative' }}">
                                            ${{ "{:,.2f}".format(investment.profit) }}
                                        </td>
                                        <td class="{{ 'profit-positive' if investment.profit_rate >= 0 else 'profit-negative' }}">
                                            {{ "{:.2f}".format(investment.profit_rate) }}%
                                        </td>
                                        <td>
                                            <form method="POST" style="display: inline;">
                                                <input type="hidden" name="action" value="delete">
                                                <input type="hidden" name="ticker" value="{{ investment.ticker }}">
                                                <button type="submit" class="btn btn-danger btn-sm" 
                                                        onclick="return confirm('정말 삭제하시겠습니까?')">
                                                    <i class="fas fa-trash"></i>
                                                </button>
                                            </form>
                                        </td>
                                    </tr>
                                    {% endfor %}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
                
                <!-- 차트 -->
                <div class="card">
                    <div class="card-header">
                        <h4><i class="fas fa-chart-pie me-2"></i>종목별 비중</h4>
                    </div>
                    <div class="card-body">
                        <div class="chart-container">
                            <canvas id="portfolioChart"></canvas>
                        </div>
                    </div>
                </div>
                {% endif %}
                
                <div class="card">
                    <div class="card-body">
                        <h5><i class="fas fa-info-circle me-2"></i>사용 방법</h5>
                        <ol class="mb-0">
                            <li><strong>종목명</strong>: 투자한 종목의 티커 심볼을 입력하세요 (예: AAPL, SPY, QQQ).</li>
                            <li><strong>매수가</strong>: 주식을 매수한 가격을 달러로 입력하세요.</li>
                            <li><strong>수량</strong>: 보유 주식 수량을 입력하세요.</li>
                            <li><strong>현재가</strong>: 현재 주식 가격을 달러로 입력하세요.</li>
                            <li>투자 수익과 수익률이 자동으로 계산되어 표시됩니다.</li>
                            <li>여러 종목을 추가하여 포트폴리오를 관리할 수 있습니다.</li>
                        </ol>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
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
        document.getElementById('investmentForm').addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>추가 중...';
            submitBtn.disabled = true;
        });
        
        // 포트폴리오 차트
        {% if investments %}
        const ctx = document.getElementById('portfolioChart').getContext('2d');
        const portfolioData = {
            labels: [{% for investment in investments %}'{{ investment.ticker }}'{% if not loop.last %},{% endif %}{% endfor %}],
            datasets: [{
                data: [{% for investment in investments %}{{ investment.current_value }}{% if not loop.last %},{% endif %}{% endfor %}],
                backgroundColor: [
                    '#667eea', '#764ba2', '#10b981', '#f59e0b', '#ef4444', 
                    '#8b5cf6', '#06b6d4', '#84cc16', '#f97316', '#ec4899'
                ],
                borderWidth: 2,
                borderColor: '#fff'
            }]
        };
        
        new Chart(ctx, {
            type: 'doughnut',
            data: portfolioData,
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 20,
                            usePointStyle: true
                        }
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                const label = context.label || '';
                                const value = context.parsed;
                                const total = context.dataset.data.reduce((a, b) => a + b, 0);
                                const percentage = ((value / total) * 100).toFixed(1);
                                return `${label}: $${value.toFixed(2)} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });
        {% endif %}
    </script>
</body>
</html>
"""

class Investment:
    """투자 정보를 담는 클래스"""
    def __init__(self, ticker, buy_price, quantity, current_price):
        self.ticker = ticker.upper()
        self.buy_price = float(buy_price)
        self.quantity = int(quantity)
        self.current_price = float(current_price)
        
        # 계산된 값들
        self.total_invested = self.buy_price * self.quantity
        self.current_value = self.current_price * self.quantity
        self.profit = self.current_value - self.total_invested
        self.profit_rate = (self.profit / self.total_invested) * 100 if self.total_invested > 0 else 0

class InvestmentTracker:
    """투자 수익 관리 클래스"""
    def __init__(self):
        self.investments = []
    
    def add_investment(self, ticker, buy_price, quantity, current_price):
        """새로운 투자 추가"""
        investment = Investment(ticker, buy_price, quantity, current_price)
        self.investments.append(investment)
        return investment
    
    def remove_investment(self, ticker):
        """투자 제거"""
        self.investments = [inv for inv in self.investments if inv.ticker != ticker.upper()]
    
    def get_summary(self):
        """투자 요약 정보 반환"""
        if not self.investments:
            return {
                'total_invested': 0,
                'current_value': 0,
                'total_profit': 0,
                'total_profit_rate': 0
            }
        
        total_invested = sum(inv.total_invested for inv in self.investments)
        current_value = sum(inv.current_value for inv in self.investments)
        total_profit = current_value - total_invested
        total_profit_rate = (total_profit / total_invested) * 100 if total_invested > 0 else 0
        
        return {
            'total_invested': total_invested,
            'current_value': current_value,
            'total_profit': total_profit,
            'total_profit_rate': total_profit_rate
        }

# 전역 투자 관리자 인스턴스
tracker = InvestmentTracker()

@app.route('/', methods=['GET', 'POST'])
def index():
    """메인 페이지"""
    error = None
    
    if request.method == 'POST':
        action = request.form.get('action', 'add')
        
        if action == 'add':
            try:
                # 폼 데이터 가져오기
                ticker = request.form.get('ticker', '').strip()
                buy_price = float(request.form.get('buy_price', 0))
                quantity = int(request.form.get('quantity', 0))
                current_price = float(request.form.get('current_price', 0))
                
                # 입력값 검증
                if not ticker:
                    raise ValueError("종목명을 입력해주세요.")
                if buy_price <= 0:
                    raise ValueError("매수가는 0보다 커야 합니다.")
                if quantity <= 0:
                    raise ValueError("수량은 0보다 커야 합니다.")
                if current_price <= 0:
                    raise ValueError("현재가는 0보다 커야 합니다.")
                
                # 중복 종목 확인
                existing_tickers = [inv.ticker for inv in tracker.investments]
                if ticker.upper() in existing_tickers:
                    raise ValueError(f"'{ticker}' 종목이 이미 존재합니다.")
                
                # 투자 추가
                tracker.add_investment(ticker, buy_price, quantity, current_price)
                
            except ValueError as e:
                error = str(e)
            except Exception as e:
                error = f"예상치 못한 오류가 발생했습니다: {str(e)}"
        
        elif action == 'delete':
            try:
                ticker = request.form.get('ticker', '').strip()
                if ticker:
                    tracker.remove_investment(ticker)
            except Exception as e:
                error = f"삭제 중 오류가 발생했습니다: {str(e)}"
    
    # 요약 정보 계산
    summary = tracker.get_summary()
    
    return render_template_string(HTML_TEMPLATE, 
                                investments=tracker.investments, 
                                summary=summary, 
                                error=error)

@app.route('/api/investments', methods=['GET'])
def api_get_investments():
    """투자 목록 API"""
    return jsonify({
        'success': True,
        'investments': [
            {
                'ticker': inv.ticker,
                'buy_price': inv.buy_price,
                'quantity': inv.quantity,
                'current_price': inv.current_price,
                'total_invested': inv.total_invested,
                'current_value': inv.current_value,
                'profit': inv.profit,
                'profit_rate': inv.profit_rate
            }
            for inv in tracker.investments
        ],
        'summary': tracker.get_summary(),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/investments', methods=['POST'])
def api_add_investment():
    """투자 추가 API"""
    try:
        data = request.get_json()
        
        ticker = data.get('ticker', '').strip()
        buy_price = float(data.get('buy_price', 0))
        quantity = int(data.get('quantity', 0))
        current_price = float(data.get('current_price', 0))
        
        # 입력값 검증
        if not ticker:
            return jsonify({'error': '종목명을 입력해주세요.'}), 400
        if buy_price <= 0 or quantity <= 0 or current_price <= 0:
            return jsonify({'error': '모든 값은 0보다 커야 합니다.'}), 400
        
        # 중복 종목 확인
        existing_tickers = [inv.ticker for inv in tracker.investments]
        if ticker.upper() in existing_tickers:
            return jsonify({'error': f"'{ticker}' 종목이 이미 존재합니다."}), 400
        
        # 투자 추가
        investment = tracker.add_investment(ticker, buy_price, quantity, current_price)
        
        return jsonify({
            'success': True,
            'investment': {
                'ticker': investment.ticker,
                'buy_price': investment.buy_price,
                'quantity': investment.quantity,
                'current_price': investment.current_price,
                'total_invested': investment.total_invested,
                'current_value': investment.current_value,
                'profit': investment.profit,
                'profit_rate': investment.profit_rate
            },
            'summary': tracker.get_summary(),
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/investments/<ticker>', methods=['DELETE'])
def api_delete_investment(ticker):
    """투자 삭제 API"""
    try:
        tracker.remove_investment(ticker)
        return jsonify({
            'success': True,
            'message': f"'{ticker}' 투자가 삭제되었습니다.",
            'summary': tracker.get_summary(),
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """헬스 체크 엔드포인트"""
    return jsonify({
        'status': 'healthy',
        'service': 'Investment Tracker',
        'version': '1.0',
        'investments_count': len(tracker.investments),
        'timestamp': datetime.now().isoformat()
    })

def test_investment_tracker():
    """오프라인 테스트 함수"""
    print("\n" + "="*60)
    print("🧪 ETF/주식 투자수익 관리 프로그램 오프라인 테스트")
    print("="*60)
    
    # 테스트용 투자 관리자 생성
    test_tracker = InvestmentTracker()
    
    # 테스트 케이스들
    test_investments = [
        {
            "name": "애플 주식",
            "ticker": "AAPL",
            "buy_price": 150.0,
            "quantity": 10,
            "current_price": 160.0
        },
        {
            "name": "SPY ETF",
            "ticker": "SPY", 
            "buy_price": 400.0,
            "quantity": 5,
            "current_price": 420.0
        },
        {
            "name": "테슬라 주식",
            "ticker": "TSLA",
            "buy_price": 200.0,
            "quantity": 20,
            "current_price": 180.0
        }
    ]
    
    print("\n📊 테스트 투자 데이터 추가 중...")
    for investment in test_investments:
        tracker.add_investment(
            investment["ticker"],
            investment["buy_price"],
            investment["quantity"],
            investment["current_price"]
        )
        print(f"✅ {investment['name']} ({investment['ticker']}) 추가 완료")
    
    print("\n" + "="*60)
    print("📈 투자 포트폴리오 분석")
    print("="*60)
    
    # 개별 투자 분석
    for investment in tracker.investments:
        print(f"\n📋 {investment.ticker}")
        print("-" * 30)
        print(f"💰 매수가: ${investment.buy_price:.2f}")
        print(f"📊 수량: {investment.quantity}주")
        print(f"💵 현재가: ${investment.current_price:.2f}")
        print(f"💸 투자금액: ${investment.total_invested:,.2f}")
        print(f"📈 현재가치: ${investment.current_value:,.2f}")
        print(f"📊 수익/손실: ${investment.profit:,.2f}")
        print(f"📈 수익률: {investment.profit_rate:.2f}%")
        
        if investment.profit >= 0:
            print("✅ 수익 발생!")
        else:
            print("❌ 손실 발생!")
    
    # 전체 포트폴리오 요약
    summary = tracker.get_summary()
    print("\n" + "="*60)
    print("📊 전체 포트폴리오 요약")
    print("="*60)
    print(f"💰 총 투자금액: ${summary['total_invested']:,.2f}")
    print(f"📈 현재 평가금액: ${summary['current_value']:,.2f}")
    print(f"📊 총 수익/손실: ${summary['total_profit']:,.2f}")
    print(f"📈 총 수익률: {summary['total_profit_rate']:.2f}%")
    
    if summary['total_profit'] >= 0:
        print("✅ 전체적으로 수익 발생!")
    else:
        print("❌ 전체적으로 손실 발생!")
    
    print("\n" + "="*60)
    print("✅ 오프라인 테스트 완료!")
    print("="*60)
    
    # 인터랙티브 테스트
    print("\n🎮 인터랙티브 테스트 모드")
    print("직접 투자 데이터를 입력하여 테스트해보세요!")
    print("(종료하려면 'quit' 입력)")
    
    while True:
        try:
            print("\n" + "-"*40)
            user_input = input("테스트를 계속하시겠습니까? (y/n): ").lower()
            
            if user_input in ['n', 'no', 'quit', 'exit']:
                break
                
            if user_input in ['y', 'yes', '']:
                print("\n📝 투자 수익 계산기")
                
                ticker = input("종목명 (예: AAPL): ").upper()
                buy_price = float(input("매수가 ($): "))
                quantity = int(input("수량: "))
                current_price = float(input("현재가 ($): "))
                
                investment = tracker.add_investment(ticker, buy_price, quantity, current_price)
                
                print(f"\n📊 계산 결과:")
                print(f"💰 매수가: ${investment.buy_price:.2f}")
                print(f"📊 수량: {investment.quantity}주")
                print(f"💵 현재가: ${investment.current_price:.2f}")
                print(f"💸 투자금액: ${investment.total_invested:,.2f}")
                print(f"📈 현재가치: ${investment.current_value:,.2f}")
                print(f"📊 수익/손실: ${investment.profit:,.2f}")
                print(f"📈 수익률: {investment.profit_rate:.2f}%")
                
                if investment.profit >= 0:
                    print("✅ 수익 발생!")
                else:
                    print("❌ 손실 발생!")
                    
        except ValueError:
            print("❌ 올바른 숫자를 입력해주세요.")
        except KeyboardInterrupt:
            print("\n\n👋 테스트를 종료합니다.")
            break
        except Exception as e:
            print(f"❌ 오류 발생: {str(e)}")
    
    print("\n🎉 ETF/주식 투자수익 관리 프로그램 테스트 완료!")

if __name__ == '__main__':
    print("ETF/주식 투자수익 관리 프로그램 시작 중...")
    print("서비스: 여러 종목의 투자 수익 관리 및 분석")
    print("접속: http://localhost:5001")
    print("API: http://localhost:5001/api/investments")
    print("헬스체크: http://localhost:5001/health")
    print("-" * 50)
    
    # 오프라인 테스트 모드
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        print("오프라인 테스트 모드 실행 중...")
        test_investment_tracker()
    else:
        app.run(
            host='0.0.0.0',
            port=5001,
            debug=True,
            threaded=True
        )
