#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
적립식 투자수익 관리 프로그램 (DCA Tracker)
정기적으로 투자하는 적립식 투자의 수익을 관리하고 분석하는 웹 애플리케이션

Author: WebTools Hub
Version: 1.0
"""

from flask import Flask, render_template_string, request, jsonify
import json
from datetime import datetime, date
from collections import defaultdict

app = Flask(__name__)

# HTML 템플릿
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>적립식 투자수익 관리 - WebTools Hub</title>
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
        .date-badge {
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
        .investment-timeline {
            position: relative;
            padding-left: 2rem;
        }
        .timeline-item {
            position: relative;
            margin-bottom: 1rem;
            padding-left: 2rem;
        }
        .timeline-item::before {
            content: '';
            position: absolute;
            left: -1.5rem;
            top: 0.5rem;
            width: 12px;
            height: 12px;
            background: #667eea;
            border-radius: 50%;
            border: 3px solid white;
            box-shadow: 0 0 0 3px #667eea;
        }
        .timeline-item::after {
            content: '';
            position: absolute;
            left: -1.2rem;
            top: 1.5rem;
            width: 2px;
            height: calc(100% + 1rem);
            background: #e9ecef;
        }
        .timeline-item:last-child::after {
            display: none;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-header text-center">
                        <h2><i class="fas fa-piggy-bank me-2"></i>적립식 투자수익 관리</h2>
                        <p class="mb-0">정기 투자의 수익을 체계적으로 관리하세요</p>
                    </div>
                    <div class="card-body">
                        <form method="POST" id="dcaForm">
                            <div class="row">
                                <div class="col-md-3 mb-3">
                                    <label for="investment_date" class="form-label">
                                        <i class="fas fa-calendar me-1"></i>투자일
                                    </label>
                                    <input type="date" class="form-control" id="investment_date" name="investment_date" 
                                           value="{{ today }}" required>
                                </div>
                                <div class="col-md-3 mb-3">
                                    <label for="amount_invested" class="form-label">
                                        <i class="fas fa-dollar-sign me-1"></i>투자금액
                                    </label>
                                    <div class="input-group">
                                        <span class="input-group-text">$</span>
                                        <input type="number" class="form-control" id="amount_invested" name="amount_invested" 
                                               placeholder="예: 1000" step="0.01" required>
                                    </div>
                                </div>
                                <div class="col-md-3 mb-3">
                                    <label for="price_at_investment" class="form-label">
                                        <i class="fas fa-chart-line me-1"></i>투자시 가격
                                    </label>
                                    <div class="input-group">
                                        <span class="input-group-text">$</span>
                                        <input type="number" class="form-control" id="price_at_investment" name="price_at_investment" 
                                               placeholder="예: 150.00" step="0.01" required>
                                    </div>
                                </div>
                                <div class="col-md-3 mb-3">
                                    <label for="current_price" class="form-label">
                                        <i class="fas fa-chart-line me-1"></i>현재 가격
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
                                    <i class="fas fa-plus me-2"></i>투자 기록 추가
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
                            <div class="summary-value">{{ "{:,.2f}".format(summary.total_units) }}</div>
                            <div class="summary-label">총 보유 수량</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card">
                            <div class="summary-value">{{ "{:.2f}".format(summary.average_buy_price) }}</div>
                            <div class="summary-label">평균 매수가 ($)</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card {{ 'loss' if summary.profit < 0 else '' }}">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.profit) }}</div>
                            <div class="summary-label">수익/손실 ($)</div>
                        </div>
                    </div>
                </div>
                
                <div class="row">
                    <div class="col-md-6 mb-3">
                        <div class="summary-card">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.current_value) }}</div>
                            <div class="summary-label">현재 평가금액 ($)</div>
                        </div>
                    </div>
                    <div class="col-md-6 mb-3">
                        <div class="summary-card {{ 'loss' if summary.profit_rate < 0 else '' }}">
                            <div class="summary-value">{{ "{:.2f}".format(summary.profit_rate) }}%</div>
                            <div class="summary-label">수익률</div>
                        </div>
                    </div>
                </div>
                
                <!-- 투자 목록 -->
                <div class="card">
                    <div class="card-header">
                        <h4><i class="fas fa-list me-2"></i>투자 기록</h4>
                    </div>
                    <div class="card-body">
                        <div class="table-responsive">
                            <table class="table table-hover">
                                <thead>
                                    <tr>
                                        <th>투자일</th>
                                        <th>투자금액</th>
                                        <th>투자시 가격</th>
                                        <th>현재 가격</th>
                                        <th>보유 수량</th>
                                        <th>현재 가치</th>
                                        <th>수익/손실</th>
                                        <th>수익률</th>
                                        <th>액션</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {% for investment in investments %}
                                    <tr>
                                        <td>
                                            <span class="date-badge">{{ investment.date }}</span>
                                        </td>
                                        <td>${{ "{:,.2f}".format(investment.amount_invested) }}</td>
                                        <td>${{ "{:.2f}".format(investment.price_at_investment) }}</td>
                                        <td>${{ "{:.2f}".format(investment.current_price) }}</td>
                                        <td>{{ "{:.4f}".format(investment.units_acquired) }}</td>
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
                                                <input type="hidden" name="investment_id" value="{{ investment.id }}">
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
                
                <!-- 투자 타임라인 -->
                <div class="card">
                    <div class="card-header">
                        <h4><i class="fas fa-history me-2"></i>투자 타임라인</h4>
                    </div>
                    <div class="card-body">
                        <div class="investment-timeline">
                            {% for investment in investments %}
                            <div class="timeline-item">
                                <div class="d-flex justify-content-between align-items-center">
                                    <div>
                                        <h6 class="mb-1">{{ investment.date }}</h6>
                                        <p class="mb-0 text-muted">
                                            ${{ "{:,.2f}".format(investment.amount_invested) }} 투자 
                                            @ ${{ "{:.2f}".format(investment.price_at_investment) }}
                                        </p>
                                    </div>
                                    <div class="text-end">
                                        <small class="text-muted">{{ "{:.4f}".format(investment.units_acquired) }} 단위</small>
                                        <br>
                                        <span class="{{ 'profit-positive' if investment.profit >= 0 else 'profit-negative' }}">
                                            {{ "{:.2f}".format(investment.profit_rate) }}%
                                        </span>
                                    </div>
                                </div>
                            </div>
                            {% endfor %}
                        </div>
                    </div>
                </div>
                
                <!-- 차트 -->
                <div class="card">
                    <div class="card-header">
                        <h4><i class="fas fa-chart-area me-2"></i>투자 성과 차트</h4>
                    </div>
                    <div class="card-body">
                        <div class="chart-container">
                            <canvas id="investmentChart"></canvas>
                        </div>
                    </div>
                </div>
                {% endif %}
                
                <div class="card">
                    <div class="card-body">
                        <h5><i class="fas fa-info-circle me-2"></i>사용 방법</h5>
                        <ol class="mb-0">
                            <li><strong>투자일</strong>: 투자를 실행한 날짜를 선택하세요.</li>
                            <li><strong>투자금액</strong>: 해당 날짜에 투자한 금액을 달러로 입력하세요.</li>
                            <li><strong>투자시 가격</strong>: 투자 당시의 주식/ETF 가격을 입력하세요.</li>
                            <li><strong>현재 가격</strong>: 현재 주식/ETF 가격을 입력하세요.</li>
                            <li>각 투자 기록의 수익과 수익률이 자동으로 계산됩니다.</li>
                            <li>전체 포트폴리오의 평균 매수가와 총 수익률을 확인할 수 있습니다.</li>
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
        document.getElementById('dcaForm').addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>추가 중...';
            submitBtn.disabled = true;
        });
        
        // 투자 성과 차트
        {% if investments %}
        const ctx = document.getElementById('investmentChart').getContext('2d');
        
        // 데이터 준비
        const dates = [{% for investment in investments %}'{{ investment.date }}'{% if not loop.last %},{% endif %}{% endfor %}];
        const investedAmounts = [{% for investment in investments %}{{ investment.amount_invested }}{% if not loop.last %},{% endif %}{% endfor %}];
        const currentValues = [{% for investment in investments %}{{ investment.current_value }}{% if not loop.last %},{% endif %}{% endfor %}];
        
        // 누적 데이터 계산
        let cumulativeInvested = 0;
        let cumulativeValue = 0;
        const cumulativeInvestedData = [];
        const cumulativeValueData = [];
        
        for (let i = 0; i < investedAmounts.length; i++) {
            cumulativeInvested += investedAmounts[i];
            cumulativeValue += currentValues[i];
            cumulativeInvestedData.push(cumulativeInvested);
            cumulativeValueData.push(cumulativeValue);
        }
        
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: dates,
                datasets: [
                    {
                        label: '누적 투자금액',
                        data: cumulativeInvestedData,
                        borderColor: '#667eea',
                        backgroundColor: 'rgba(102, 126, 234, 0.1)',
                        fill: false,
                        tension: 0.1
                    },
                    {
                        label: '현재 평가금액',
                        data: cumulativeValueData,
                        borderColor: '#10b981',
                        backgroundColor: 'rgba(16, 185, 129, 0.1)',
                        fill: false,
                        tension: 0.1
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'top',
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return context.dataset.label + ': $' + context.parsed.y.toFixed(2);
                            }
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return '$' + value.toFixed(0);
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

class DCAInvestment:
    """적립식 투자 정보를 담는 클래스"""
    def __init__(self, investment_id, date, amount_invested, price_at_investment, current_price):
        self.id = investment_id
        self.date = date
        self.amount_invested = float(amount_invested)
        self.price_at_investment = float(price_at_investment)
        self.current_price = float(current_price)
        
        # 계산된 값들
        self.units_acquired = self.amount_invested / self.price_at_investment
        self.current_value = self.units_acquired * self.current_price
        self.profit = self.current_value - self.amount_invested
        self.profit_rate = (self.profit / self.amount_invested) * 100 if self.amount_invested > 0 else 0

class DCATracker:
    """적립식 투자 수익 관리 클래스"""
    def __init__(self):
        self.investments = []
        self.next_id = 1
    
    def add_investment(self, date, amount_invested, price_at_investment, current_price):
        """새로운 투자 추가"""
        investment = DCAInvestment(
            self.next_id, 
            date, 
            amount_invested, 
            price_at_investment, 
            current_price
        )
        self.investments.append(investment)
        self.next_id += 1
        return investment
    
    def remove_investment(self, investment_id):
        """투자 제거"""
        self.investments = [inv for inv in self.investments if inv.id != investment_id]
    
    def get_summary(self):
        """투자 요약 정보 반환"""
        if not self.investments:
            return {
                'total_invested': 0,
                'total_units': 0,
                'average_buy_price': 0,
                'current_value': 0,
                'profit': 0,
                'profit_rate': 0
            }
        
        total_invested = sum(inv.amount_invested for inv in self.investments)
        total_units = sum(inv.units_acquired for inv in self.investments)
        average_buy_price = total_invested / total_units if total_units > 0 else 0
        current_value = sum(inv.current_value for inv in self.investments)
        profit = current_value - total_invested
        profit_rate = (profit / total_invested) * 100 if total_invested > 0 else 0
        
        return {
            'total_invested': total_invested,
            'total_units': total_units,
            'average_buy_price': average_buy_price,
            'current_value': current_value,
            'profit': profit,
            'profit_rate': profit_rate
        }

# 전역 적립식 투자 관리자 인스턴스
dca_tracker = DCATracker()

@app.route('/', methods=['GET', 'POST'])
def index():
    """메인 페이지"""
    error = None
    today = date.today().isoformat()
    
    if request.method == 'POST':
        action = request.form.get('action', 'add')
        
        if action == 'add':
            try:
                # 폼 데이터 가져오기
                investment_date = request.form.get('investment_date', '').strip()
                amount_invested = float(request.form.get('amount_invested', 0))
                price_at_investment = float(request.form.get('price_at_investment', 0))
                current_price = float(request.form.get('current_price', 0))
                
                # 입력값 검증
                if not investment_date:
                    raise ValueError("투자일을 선택해주세요.")
                if amount_invested <= 0:
                    raise ValueError("투자금액은 0보다 커야 합니다.")
                if price_at_investment <= 0:
                    raise ValueError("투자시 가격은 0보다 커야 합니다.")
                if current_price <= 0:
                    raise ValueError("현재 가격은 0보다 커야 합니다.")
                
                # 투자 추가
                dca_tracker.add_investment(
                    investment_date, 
                    amount_invested, 
                    price_at_investment, 
                    current_price
                )
                
            except ValueError as e:
                error = str(e)
            except Exception as e:
                error = f"예상치 못한 오류가 발생했습니다: {str(e)}"
        
        elif action == 'delete':
            try:
                investment_id = int(request.form.get('investment_id', 0))
                if investment_id:
                    dca_tracker.remove_investment(investment_id)
            except Exception as e:
                error = f"삭제 중 오류가 발생했습니다: {str(e)}"
    
    # 날짜순으로 정렬
    investments = sorted(dca_tracker.investments, key=lambda x: x.date)
    
    # 요약 정보 계산
    summary = dca_tracker.get_summary()
    
    return render_template_string(HTML_TEMPLATE, 
                                investments=investments, 
                                summary=summary, 
                                error=error,
                                today=today)

@app.route('/api/investments', methods=['GET'])
def api_get_investments():
    """투자 목록 API"""
    investments = sorted(dca_tracker.investments, key=lambda x: x.date)
    return jsonify({
        'success': True,
        'investments': [
            {
                'id': inv.id,
                'date': inv.date,
                'amount_invested': inv.amount_invested,
                'price_at_investment': inv.price_at_investment,
                'current_price': inv.current_price,
                'units_acquired': inv.units_acquired,
                'current_value': inv.current_value,
                'profit': inv.profit,
                'profit_rate': inv.profit_rate
            }
            for inv in investments
        ],
        'summary': dca_tracker.get_summary(),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/investments', methods=['POST'])
def api_add_investment():
    """투자 추가 API"""
    try:
        data = request.get_json()
        
        investment_date = data.get('investment_date', '').strip()
        amount_invested = float(data.get('amount_invested', 0))
        price_at_investment = float(data.get('price_at_investment', 0))
        current_price = float(data.get('current_price', 0))
        
        # 입력값 검증
        if not investment_date:
            return jsonify({'error': '투자일을 선택해주세요.'}), 400
        if amount_invested <= 0 or price_at_investment <= 0 or current_price <= 0:
            return jsonify({'error': '모든 값은 0보다 커야 합니다.'}), 400
        
        # 투자 추가
        investment = dca_tracker.add_investment(
            investment_date, 
            amount_invested, 
            price_at_investment, 
            current_price
        )
        
        return jsonify({
            'success': True,
            'investment': {
                'id': investment.id,
                'date': investment.date,
                'amount_invested': investment.amount_invested,
                'price_at_investment': investment.price_at_investment,
                'current_price': investment.current_price,
                'units_acquired': investment.units_acquired,
                'current_value': investment.current_value,
                'profit': investment.profit,
                'profit_rate': investment.profit_rate
            },
            'summary': dca_tracker.get_summary(),
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/investments/<int:investment_id>', methods=['DELETE'])
def api_delete_investment(investment_id):
    """투자 삭제 API"""
    try:
        dca_tracker.remove_investment(investment_id)
        return jsonify({
            'success': True,
            'message': f"투자 기록 #{investment_id}가 삭제되었습니다.",
            'summary': dca_tracker.get_summary(),
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """헬스 체크 엔드포인트"""
    return jsonify({
        'status': 'healthy',
        'service': 'DCA Tracker',
        'version': '1.0',
        'investments_count': len(dca_tracker.investments),
        'timestamp': datetime.now().isoformat()
    })

def test_dca_tracker():
    """오프라인 테스트 함수"""
    print("\n" + "="*60)
    print("🧪 적립식 투자수익 관리 프로그램 오프라인 테스트")
    print("="*60)
    
    # 테스트용 DCA 관리자 생성
    test_tracker = DCATracker()
    
    # 테스트 케이스들
    test_investments = [
        {
            "date": "2024-01-01",
            "amount_invested": 1000,
            "price_at_investment": 150.0,
            "current_price": 160.0
        },
        {
            "date": "2024-02-01", 
            "amount_invested": 1000,
            "price_at_investment": 155.0,
            "current_price": 160.0
        },
        {
            "date": "2024-03-01",
            "amount_invested": 1000,
            "price_at_investment": 145.0,
            "current_price": 160.0
        },
        {
            "date": "2024-04-01",
            "amount_invested": 1000,
            "price_at_investment": 160.0,
            "current_price": 160.0
        }
    ]
    
    print("\n📊 테스트 적립식 투자 데이터 추가 중...")
    for investment in test_investments:
        test_tracker.add_investment(
            investment["date"],
            investment["amount_invested"],
            investment["price_at_investment"],
            investment["current_price"]
        )
        print(f"✅ {investment['date']}: ${investment['amount_invested']} @ ${investment['price_at_investment']}")
    
    print("\n" + "="*60)
    print("📈 적립식 투자 분석")
    print("="*60)
    
    # 개별 투자 분석
    for investment in test_tracker.investments:
        print(f"\n📋 {investment.date}")
        print("-" * 30)
        print(f"💰 투자금액: ${investment.amount_invested:,.2f}")
        print(f"💵 투자시 가격: ${investment.price_at_investment:.2f}")
        print(f"📊 현재 가격: ${investment.current_price:.2f}")
        print(f"📈 보유 수량: {investment.units_acquired:.4f} 단위")
        print(f"💸 현재 가치: ${investment.current_value:,.2f}")
        print(f"📊 수익/손실: ${investment.profit:,.2f}")
        print(f"📈 수익률: {investment.profit_rate:.2f}%")
        
        if investment.profit >= 0:
            print("✅ 수익 발생!")
        else:
            print("❌ 손실 발생!")
    
    # 전체 요약
    summary = test_tracker.get_summary()
    print("\n" + "="*60)
    print("📊 전체 적립식 투자 요약")
    print("="*60)
    print(f"💰 총 투자금액: ${summary['total_invested']:,.2f}")
    print(f"📈 총 보유 수량: {summary['total_units']:.4f} 단위")
    print(f"📊 평균 매수가: ${summary['average_buy_price']:.2f}")
    print(f"💵 현재 평가금액: ${summary['current_value']:,.2f}")
    print(f"📊 총 수익/손실: ${summary['profit']:,.2f}")
    print(f"📈 총 수익률: {summary['profit_rate']:.2f}%")
    
    if summary['profit'] >= 0:
        print("✅ 전체적으로 수익 발생!")
    else:
        print("❌ 전체적으로 손실 발생!")
    
    print("\n" + "="*60)
    print("✅ 오프라인 테스트 완료!")
    print("="*60)
    
    # 인터랙티브 테스트
    print("\n🎮 인터랙티브 테스트 모드")
    print("직접 적립식 투자 데이터를 입력하여 테스트해보세요!")
    print("(종료하려면 'quit' 입력)")
    
    while True:
        try:
            print("\n" + "-"*40)
            user_input = input("테스트를 계속하시겠습니까? (y/n): ").lower()
            
            if user_input in ['n', 'no', 'quit', 'exit']:
                break
                
            if user_input in ['y', 'yes', '']:
                print("\n📝 적립식 투자 계산기")
                
                date = input("투자일 (YYYY-MM-DD): ")
                amount_invested = float(input("투자금액 ($): "))
                price_at_investment = float(input("투자시 가격 ($): "))
                current_price = float(input("현재 가격 ($): "))
                
                investment = test_tracker.add_investment(date, amount_invested, price_at_investment, current_price)
                
                print(f"\n📊 계산 결과:")
                print(f"💰 투자금액: ${investment.amount_invested:,.2f}")
                print(f"💵 투자시 가격: ${investment.price_at_investment:.2f}")
                print(f"📊 현재 가격: ${investment.current_price:.2f}")
                print(f"📈 보유 수량: {investment.units_acquired:.4f} 단위")
                print(f"💸 현재 가치: ${investment.current_value:,.2f}")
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
    
    print("\n🎉 적립식 투자수익 관리 프로그램 테스트 완료!")

if __name__ == '__main__':
    print("적립식 투자수익 관리 프로그램 시작 중...")
    print("서비스: 정기 투자의 수익 관리 및 분석")
    print("접속: http://localhost:5002")
    print("API: http://localhost:5002/api/investments")
    print("헬스체크: http://localhost:5002/health")
    print("-" * 50)
    
    # 오프라인 테스트 모드
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        print("오프라인 테스트 모드 실행 중...")
        test_dca_tracker()
    else:
        app.run(
            host='0.0.0.0',
            port=5002,
            debug=True,
            threaded=True
        )
