#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
고급 가계부 (Smart Ledger)
손익관리 개념의 고급 가계부 웹 애플리케이션

Author: WebTools Hub
Version: 1.0
"""

from flask import Flask, render_template_string, request, jsonify
import json
from datetime import datetime, date
from collections import defaultdict
import calendar

app = Flask(__name__)

# HTML 템플릿
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>고급 가계부 - WebTools Hub</title>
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
        .summary-card.neutral {
            background: linear-gradient(135deg, #6b7280 0%, #4b5563 100%);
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
        .income-positive {
            color: #10b981;
            font-weight: bold;
        }
        .expense-negative {
            color: #ef4444;
            font-weight: bold;
        }
        .category-badge {
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-weight: 600;
            font-size: 0.8rem;
        }
        .category-income {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
        }
        .category-expense {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            color: white;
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
        .filter-section {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 1rem;
            margin-bottom: 1rem;
        }
        .nav-pills .nav-link {
            border-radius: 10px;
            margin-right: 0.5rem;
        }
        .nav-pills .nav-link.active {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-header text-center">
                        <h2><i class="fas fa-wallet me-2"></i>고급 가계부</h2>
                        <p class="mb-0">손익관리 개념의 스마트 가계부</p>
                    </div>
                    <div class="card-body">
                        <form method="POST" id="ledgerForm">
                            <div class="row">
                                <div class="col-md-2 mb-3">
                                    <label for="transaction_type" class="form-label">
                                        <i class="fas fa-exchange-alt me-1"></i>구분
                                    </label>
                                    <select class="form-control" id="transaction_type" name="transaction_type" required>
                                        <option value="">선택</option>
                                        <option value="income">수입</option>
                                        <option value="expense">지출</option>
                                    </select>
                                </div>
                                <div class="col-md-2 mb-3">
                                    <label for="transaction_date" class="form-label">
                                        <i class="fas fa-calendar me-1"></i>날짜
                                    </label>
                                    <input type="date" class="form-control" id="transaction_date" name="transaction_date" 
                                           value="{{ today }}" required>
                                </div>
                                <div class="col-md-2 mb-3">
                                    <label for="category" class="form-label">
                                        <i class="fas fa-tag me-1"></i>카테고리
                                    </label>
                                    <select class="form-control" id="category" name="category" required>
                                        <option value="">선택</option>
                                        <option value="급여">급여</option>
                                        <option value="부업">부업</option>
                                        <option value="투자수익">투자수익</option>
                                        <option value="기타수입">기타수입</option>
                                        <option value="식비">식비</option>
                                        <option value="교통비">교통비</option>
                                        <option value="주거비">주거비</option>
                                        <option value="의료비">의료비</option>
                                        <option value="교육비">교육비</option>
                                        <option value="쇼핑">쇼핑</option>
                                        <option value="기타지출">기타지출</option>
                                    </select>
                                </div>
                                <div class="col-md-2 mb-3">
                                    <label for="amount" class="form-label">
                                        <i class="fas fa-won-sign me-1"></i>금액
                                    </label>
                                    <div class="input-group">
                                        <span class="input-group-text">₩</span>
                                        <input type="number" class="form-control" id="amount" name="amount" 
                                               placeholder="예: 100000" step="1000" required>
                                    </div>
                                </div>
                                <div class="col-md-3 mb-3">
                                    <label for="memo" class="form-label">
                                        <i class="fas fa-sticky-note me-1"></i>메모
                                    </label>
                                    <input type="text" class="form-control" id="memo" name="memo" 
                                           placeholder="예: 월급, 점심식사">
                                </div>
                                <div class="col-md-1 mb-3 d-flex align-items-end">
                                    <button type="submit" class="btn btn-primary w-100">
                                        <i class="fas fa-plus"></i>
                                    </button>
                                </div>
                            </div>
                        </form>
                        
                        {% if error %}
                        <div class="alert alert-danger mt-3">
                            <i class="fas fa-exclamation-triangle me-2"></i>{{ error }}
                        </div>
                        {% endif %}
                    </div>
                </div>
                
                <!-- 필터 섹션 -->
                <div class="filter-section">
                    <div class="row align-items-center">
                        <div class="col-md-6">
                            <h5 class="mb-0"><i class="fas fa-filter me-2"></i>필터</h5>
                        </div>
                        <div class="col-md-6">
                            <form method="GET" class="d-flex gap-2">
                                <select name="filter_month" class="form-control">
                                    <option value="">전체</option>
                                    {% for month in months %}
                                    <option value="{{ month }}" {{ 'selected' if filter_month == month else '' }}>
                                        {{ month }}
                                    </option>
                                    {% endfor %}
                                </select>
                                <select name="filter_category" class="form-control">
                                    <option value="">전체 카테고리</option>
                                    {% for category in categories %}
                                    <option value="{{ category }}" {{ 'selected' if filter_category == category else '' }}>
                                        {{ category }}
                                    </option>
                                    {% endfor %}
                                </select>
                                <button type="submit" class="btn btn-outline-primary">
                                    <i class="fas fa-search"></i>
                                </button>
                            </form>
                        </div>
                    </div>
                </div>
                
                {% if transactions %}
                <!-- 요약 정보 -->
                <div class="row">
                    <div class="col-md-3 mb-3">
                        <div class="summary-card">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.total_income) }}</div>
                            <div class="summary-label">총 수입 (원)</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.total_expense) }}</div>
                            <div class="summary-label">총 지출 (원)</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card {{ 'loss' if summary.net_profit < 0 else 'neutral' if summary.net_profit == 0 else '' }}">
                            <div class="summary-value">{{ "{:,.0f}".format(summary.net_profit) }}</div>
                            <div class="summary-label">순수익 (원)</div>
                        </div>
                    </div>
                    <div class="col-md-3 mb-3">
                        <div class="summary-card {{ 'loss' if summary.net_profit < 0 else 'neutral' if summary.net_profit == 0 else '' }}">
                            <div class="summary-value">{{ "{:.1f}".format(summary.savings_rate) }}%</div>
                            <div class="summary-label">저축률</div>
                        </div>
                    </div>
                </div>
                
                <!-- 거래 목록 -->
                <div class="card">
                    <div class="card-header">
                        <h4><i class="fas fa-list me-2"></i>거래 내역</h4>
                    </div>
                    <div class="card-body">
                        <div class="table-responsive">
                            <table class="table table-hover">
                                <thead>
                                    <tr>
                                        <th>구분</th>
                                        <th>날짜</th>
                                        <th>카테고리</th>
                                        <th>금액</th>
                                        <th>메모</th>
                                        <th>액션</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {% for transaction in transactions %}
                                    <tr>
                                        <td>
                                            <span class="category-badge {{ 'category-income' if transaction.type == 'income' else 'category-expense' }}">
                                                {{ '수입' if transaction.type == 'income' else '지출' }}
                                            </span>
                                        </td>
                                        <td>{{ transaction.date }}</td>
                                        <td>{{ transaction.category }}</td>
                                        <td class="{{ 'income-positive' if transaction.type == 'income' else 'expense-negative' }}">
                                            {{ '+' if transaction.type == 'income' else '-' }}{{ "{:,.0f}".format(transaction.amount) }}원
                                        </td>
                                        <td>{{ transaction.memo or '-' }}</td>
                                        <td>
                                            <form method="POST" style="display: inline;">
                                                <input type="hidden" name="action" value="delete">
                                                <input type="hidden" name="transaction_id" value="{{ transaction.id }}">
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
                
                <!-- 카테고리별 분석 -->
                <div class="row">
                    <div class="col-md-6">
                        <div class="card">
                            <div class="card-header">
                                <h4><i class="fas fa-chart-pie me-2"></i>수입 카테고리</h4>
                            </div>
                            <div class="card-body">
                                <div class="chart-container">
                                    <canvas id="incomeChart"></canvas>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="card">
                            <div class="card-header">
                                <h4><i class="fas fa-chart-pie me-2"></i>지출 카테고리</h4>
                            </div>
                            <div class="card-body">
                                <div class="chart-container">
                                    <canvas id="expenseChart"></canvas>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                
                <!-- 월별 트렌드 -->
                <div class="card">
                    <div class="card-header">
                        <h4><i class="fas fa-chart-line me-2"></i>월별 수입/지출 트렌드</h4>
                    </div>
                    <div class="card-body">
                        <div class="chart-container">
                            <canvas id="trendChart"></canvas>
                        </div>
                    </div>
                </div>
                {% endif %}
                
                <div class="card">
                    <div class="card-body">
                        <h5><i class="fas fa-info-circle me-2"></i>사용 방법</h5>
                        <ol class="mb-0">
                            <li><strong>구분</strong>: 수입 또는 지출을 선택하세요.</li>
                            <li><strong>날짜</strong>: 거래가 발생한 날짜를 선택하세요.</li>
                            <li><strong>카테고리</strong>: 적절한 카테고리를 선택하세요.</li>
                            <li><strong>금액</strong>: 거래 금액을 원화로 입력하세요.</li>
                            <li><strong>메모</strong>: 거래에 대한 간단한 메모를 입력하세요 (선택사항).</li>
                            <li>필터를 사용하여 특정 월이나 카테고리별로 거래 내역을 확인할 수 있습니다.</li>
                            <li>차트를 통해 수입/지출 패턴을 분석할 수 있습니다.</li>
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
                    this.value = parseInt(this.value);
                }
            });
        });
        
        // 폼 제출 시 로딩 표시
        document.getElementById('ledgerForm').addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
            submitBtn.disabled = true;
        });
        
        // 차트 생성
        {% if transactions %}
        // 수입 차트
        const incomeCtx = document.getElementById('incomeChart').getContext('2d');
        const incomeData = {{ income_chart_data | tojson }};
        
        new Chart(incomeCtx, {
            type: 'doughnut',
            data: incomeData,
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 15,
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
                                return `${label}: ${value.toLocaleString()}원 (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });
        
        // 지출 차트
        const expenseCtx = document.getElementById('expenseChart').getContext('2d');
        const expenseData = {{ expense_chart_data | tojson }};
        
        new Chart(expenseCtx, {
            type: 'doughnut',
            data: expenseData,
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 15,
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
                                return `${label}: ${value.toLocaleString()}원 (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });
        
        // 트렌드 차트
        const trendCtx = document.getElementById('trendChart').getContext('2d');
        const trendData = {{ trend_chart_data | tojson }};
        
        new Chart(trendCtx, {
            type: 'line',
            data: trendData,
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
                                return context.dataset.label + ': ' + context.parsed.y.toLocaleString() + '원';
                            }
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return value.toLocaleString() + '원';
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

class Transaction:
    """거래 정보를 담는 클래스"""
    def __init__(self, transaction_id, transaction_type, date, category, amount, memo):
        self.id = transaction_id
        self.type = transaction_type  # 'income' or 'expense'
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.memo = memo

class SmartLedger:
    """고급 가계부 관리 클래스"""
    def __init__(self):
        self.transactions = []
        self.next_id = 1
    
    def add_transaction(self, transaction_type, date, category, amount, memo):
        """새로운 거래 추가"""
        transaction = Transaction(
            self.next_id,
            transaction_type,
            date,
            category,
            amount,
            memo
        )
        self.transactions.append(transaction)
        self.next_id += 1
        return transaction
    
    def remove_transaction(self, transaction_id):
        """거래 제거"""
        self.transactions = [t for t in self.transactions if t.id != transaction_id]
    
    def get_transactions(self, filter_month=None, filter_category=None):
        """필터링된 거래 목록 반환"""
        filtered = self.transactions
        
        if filter_month:
            filtered = [t for t in filtered if t.date.startswith(filter_month)]
        
        if filter_category:
            filtered = [t for t in filtered if t.category == filter_category]
        
        return sorted(filtered, key=lambda x: x.date, reverse=True)
    
    def get_summary(self, filter_month=None, filter_category=None):
        """요약 정보 반환"""
        filtered_transactions = self.get_transactions(filter_month, filter_category)
        
        total_income = sum(t.amount for t in filtered_transactions if t.type == 'income')
        total_expense = sum(t.amount for t in filtered_transactions if t.type == 'expense')
        net_profit = total_income - total_expense
        savings_rate = (net_profit / total_income * 100) if total_income > 0 else 0
        
        return {
            'total_income': total_income,
            'total_expense': total_expense,
            'net_profit': net_profit,
            'savings_rate': savings_rate
        }
    
    def get_categories(self):
        """사용된 카테고리 목록 반환"""
        categories = set()
        for transaction in self.transactions:
            categories.add(transaction.category)
        return sorted(list(categories))
    
    def get_months(self):
        """사용된 월 목록 반환"""
        months = set()
        for transaction in self.transactions:
            month = transaction.date[:7]  # YYYY-MM
            months.add(month)
        return sorted(list(months), reverse=True)
    
    def get_chart_data(self, filter_month=None, filter_category=None):
        """차트 데이터 생성"""
        filtered_transactions = self.get_transactions(filter_month, filter_category)
        
        # 수입 카테고리별 데이터
        income_by_category = defaultdict(float)
        expense_by_category = defaultdict(float)
        
        for transaction in filtered_transactions:
            if transaction.type == 'income':
                income_by_category[transaction.category] += transaction.amount
            else:
                expense_by_category[transaction.category] += transaction.amount
        
        # 월별 데이터
        monthly_data = defaultdict(lambda: {'income': 0, 'expense': 0})
        for transaction in filtered_transactions:
            month = transaction.date[:7]
            monthly_data[month][transaction.type] += transaction.amount
        
        # 차트 데이터 포맷팅
        income_chart_data = {
            'labels': list(income_by_category.keys()),
            'datasets': [{
                'data': list(income_by_category.values()),
                'backgroundColor': [
                    '#10b981', '#059669', '#047857', '#065f46', '#064e3b',
                    '#10b981', '#059669', '#047857', '#065f46', '#064e3b'
                ]
            }]
        }
        
        expense_chart_data = {
            'labels': list(expense_by_category.keys()),
            'datasets': [{
                'data': list(expense_by_category.values()),
                'backgroundColor': [
                    '#ef4444', '#dc2626', '#b91c1c', '#991b1b', '#7f1d1d',
                    '#ef4444', '#dc2626', '#b91c1c', '#991b1b', '#7f1d1d'
                ]
            }]
        }
        
        # 월별 트렌드 데이터
        sorted_months = sorted(monthly_data.keys())
        trend_chart_data = {
            'labels': sorted_months,
            'datasets': [
                {
                    'label': '수입',
                    'data': [monthly_data[month]['income'] for month in sorted_months],
                    'borderColor': '#10b981',
                    'backgroundColor': 'rgba(16, 185, 129, 0.1)',
                    'fill': False,
                    'tension': 0.1
                },
                {
                    'label': '지출',
                    'data': [monthly_data[month]['expense'] for month in sorted_months],
                    'borderColor': '#ef4444',
                    'backgroundColor': 'rgba(239, 68, 68, 0.1)',
                    'fill': False,
                    'tension': 0.1
                }
            ]
        }
        
        return income_chart_data, expense_chart_data, trend_chart_data

# 전역 가계부 관리자 인스턴스
ledger = SmartLedger()

@app.route('/', methods=['GET', 'POST'])
def index():
    """메인 페이지"""
    error = None
    today = date.today().isoformat()
    
    # 필터 파라미터
    filter_month = request.args.get('filter_month', '')
    filter_category = request.args.get('filter_category', '')
    
    if request.method == 'POST':
        action = request.form.get('action', 'add')
        
        if action == 'add':
            try:
                # 폼 데이터 가져오기
                transaction_type = request.form.get('transaction_type', '').strip()
                transaction_date = request.form.get('transaction_date', '').strip()
                category = request.form.get('category', '').strip()
                amount = float(request.form.get('amount', 0))
                memo = request.form.get('memo', '').strip()
                
                # 입력값 검증
                if not transaction_type:
                    raise ValueError("구분을 선택해주세요.")
                if not transaction_date:
                    raise ValueError("날짜를 선택해주세요.")
                if not category:
                    raise ValueError("카테고리를 선택해주세요.")
                if amount <= 0:
                    raise ValueError("금액은 0보다 커야 합니다.")
                
                # 거래 추가
                ledger.add_transaction(transaction_type, transaction_date, category, amount, memo)
                
            except ValueError as e:
                error = str(e)
            except Exception as e:
                error = f"예상치 못한 오류가 발생했습니다: {str(e)}"
        
        elif action == 'delete':
            try:
                transaction_id = int(request.form.get('transaction_id', 0))
                if transaction_id:
                    ledger.remove_transaction(transaction_id)
            except Exception as e:
                error = f"삭제 중 오류가 발생했습니다: {str(e)}"
    
    # 데이터 가져오기
    transactions = ledger.get_transactions(filter_month, filter_category)
    summary = ledger.get_summary(filter_month, filter_category)
    categories = ledger.get_categories()
    months = ledger.get_months()
    
    # 차트 데이터 생성
    income_chart_data, expense_chart_data, trend_chart_data = ledger.get_chart_data(filter_month, filter_category)
    
    return render_template_string(HTML_TEMPLATE, 
                                transactions=transactions,
                                summary=summary,
                                categories=categories,
                                months=months,
                                filter_month=filter_month,
                                filter_category=filter_category,
                                income_chart_data=income_chart_data,
                                expense_chart_data=expense_chart_data,
                                trend_chart_data=trend_chart_data,
                                error=error,
                                today=today)

@app.route('/api/transactions', methods=['GET'])
def api_get_transactions():
    """거래 목록 API"""
    filter_month = request.args.get('filter_month', '')
    filter_category = request.args.get('filter_category', '')
    
    transactions = ledger.get_transactions(filter_month, filter_category)
    summary = ledger.get_summary(filter_month, filter_category)
    
    return jsonify({
        'success': True,
        'transactions': [
            {
                'id': t.id,
                'type': t.type,
                'date': t.date,
                'category': t.category,
                'amount': t.amount,
                'memo': t.memo
            }
            for t in transactions
        ],
        'summary': summary,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/transactions', methods=['POST'])
def api_add_transaction():
    """거래 추가 API"""
    try:
        data = request.get_json()
        
        transaction_type = data.get('transaction_type', '').strip()
        transaction_date = data.get('transaction_date', '').strip()
        category = data.get('category', '').strip()
        amount = float(data.get('amount', 0))
        memo = data.get('memo', '').strip()
        
        # 입력값 검증
        if not transaction_type or not transaction_date or not category:
            return jsonify({'error': '필수 필드를 모두 입력해주세요.'}), 400
        if amount <= 0:
            return jsonify({'error': '금액은 0보다 커야 합니다.'}), 400
        
        # 거래 추가
        transaction = ledger.add_transaction(transaction_type, transaction_date, category, amount, memo)
        
        return jsonify({
            'success': True,
            'transaction': {
                'id': transaction.id,
                'type': transaction.type,
                'date': transaction.date,
                'category': transaction.category,
                'amount': transaction.amount,
                'memo': transaction.memo
            },
            'summary': ledger.get_summary(),
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/transactions/<int:transaction_id>', methods=['DELETE'])
def api_delete_transaction(transaction_id):
    """거래 삭제 API"""
    try:
        ledger.remove_transaction(transaction_id)
        return jsonify({
            'success': True,
            'message': f"거래 #{transaction_id}가 삭제되었습니다.",
            'summary': ledger.get_summary(),
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """헬스 체크 엔드포인트"""
    return jsonify({
        'status': 'healthy',
        'service': 'Smart Ledger',
        'version': '1.0',
        'transactions_count': len(ledger.transactions),
        'timestamp': datetime.now().isoformat()
    })

def test_smart_ledger():
    """오프라인 테스트 함수"""
    print("\n" + "="*60)
    print("🧪 고급 가계부 오프라인 테스트")
    print("="*60)
    
    # 테스트용 가계부 관리자 생성
    test_ledger = SmartLedger()
    
    # 테스트 케이스들
    test_transactions = [
        {"type": "income", "date": "2024-01-01", "category": "급여", "amount": 3000000, "memo": "월급"},
        {"type": "expense", "date": "2024-01-02", "category": "식비", "amount": 50000, "memo": "점심식사"},
        {"type": "expense", "date": "2024-01-03", "category": "교통비", "amount": 100000, "memo": "지하철 요금"},
        {"type": "income", "date": "2024-01-05", "category": "부업", "amount": 200000, "memo": "프리랜서 수입"},
        {"type": "expense", "date": "2024-01-10", "category": "주거비", "amount": 800000, "memo": "월세"},
        {"type": "expense", "date": "2024-01-15", "category": "쇼핑", "amount": 150000, "memo": "온라인 쇼핑"},
        {"type": "income", "date": "2024-01-20", "category": "투자수익", "amount": 50000, "memo": "배당금"},
        {"type": "expense", "date": "2024-01-25", "category": "의료비", "amount": 30000, "memo": "약값"}
    ]
    
    print("\n📊 테스트 거래 데이터 추가 중...")
    for transaction in test_transactions:
        test_ledger.add_transaction(
            transaction["type"],
            transaction["date"],
            transaction["category"],
            transaction["amount"],
            transaction["memo"]
        )
        print(f"✅ {transaction['date']}: {transaction['type']} - {transaction['category']} - {transaction['amount']:,}원")
    
    print("\n" + "="*60)
    print("📈 가계부 분석")
    print("="*60)
    
    # 거래 내역 표시
    transactions = test_ledger.get_transactions()
    print(f"\n📋 총 {len(transactions)}건의 거래 내역")
    print("-" * 50)
    
    for transaction in transactions:
        type_icon = "💰" if transaction.type == "income" else "💸"
        type_text = "수입" if transaction.type == "income" else "지출"
        amount_text = f"+{transaction.amount:,}" if transaction.type == "income" else f"-{transaction.amount:,}"
        
        print(f"{type_icon} {transaction.date} | {type_text} | {transaction.category} | {amount_text}원 | {transaction.memo}")
    
    # 요약 정보
    summary = test_ledger.get_summary()
    print("\n" + "="*60)
    print("📊 가계부 요약")
    print("="*60)
    print(f"💰 총 수입: {summary['total_income']:,.0f}원")
    print(f"💸 총 지출: {summary['total_expense']:,.0f}원")
    print(f"📊 순수익: {summary['net_profit']:,.0f}원")
    print(f"📈 저축률: {summary['savings_rate']:.1f}%")
    
    if summary['net_profit'] > 0:
        print("✅ 흑자 발생!")
    elif summary['net_profit'] < 0:
        print("❌ 적자 발생!")
    else:
        print("⚖️ 손익 없음!")
    
    # 카테고리별 분석
    income_chart, expense_chart, trend_chart = test_ledger.get_chart_data()
    
    print("\n" + "="*60)
    print("📊 카테고리별 분석")
    print("="*60)
    
    print("\n💰 수입 카테고리:")
    for i, category in enumerate(income_chart['labels']):
        amount = income_chart['datasets'][0]['data'][i]
        print(f"  • {category}: {amount:,.0f}원")
    
    print("\n💸 지출 카테고리:")
    for i, category in enumerate(expense_chart['labels']):
        amount = expense_chart['datasets'][0]['data'][i]
        print(f"  • {category}: {amount:,.0f}원")
    
    print("\n" + "="*60)
    print("✅ 오프라인 테스트 완료!")
    print("="*60)
    
    # 인터랙티브 테스트
    print("\n🎮 인터랙티브 테스트 모드")
    print("직접 거래 데이터를 입력하여 테스트해보세요!")
    print("(종료하려면 'quit' 입력)")
    
    while True:
        try:
            print("\n" + "-"*40)
            user_input = input("테스트를 계속하시겠습니까? (y/n): ").lower()
            
            if user_input in ['n', 'no', 'quit', 'exit']:
                break
                
            if user_input in ['y', 'yes', '']:
                print("\n📝 가계부 입력")
                
                transaction_type = input("구분 (income/expense): ").lower()
                date = input("날짜 (YYYY-MM-DD): ")
                category = input("카테고리: ")
                amount = float(input("금액 (원): "))
                memo = input("메모 (선택사항): ")
                
                transaction = test_ledger.add_transaction(transaction_type, date, category, amount, memo)
                
                print(f"\n📊 거래 추가 완료:")
                print(f"📅 날짜: {transaction.date}")
                print(f"📊 구분: {'수입' if transaction.type == 'income' else '지출'}")
                print(f"🏷️ 카테고리: {transaction.category}")
                print(f"💰 금액: {transaction.amount:,}원")
                print(f"📝 메모: {transaction.memo}")
                
                # 업데이트된 요약
                summary = test_ledger.get_summary()
                print(f"\n📈 업데이트된 요약:")
                print(f"💰 총 수입: {summary['total_income']:,.0f}원")
                print(f"💸 총 지출: {summary['total_expense']:,.0f}원")
                print(f"📊 순수익: {summary['net_profit']:,.0f}원")
                print(f"📈 저축률: {summary['savings_rate']:.1f}%")
                    
        except ValueError:
            print("❌ 올바른 숫자를 입력해주세요.")
        except KeyboardInterrupt:
            print("\n\n👋 테스트를 종료합니다.")
            break
        except Exception as e:
            print(f"❌ 오류 발생: {str(e)}")
    
    print("\n🎉 고급 가계부 테스트 완료!")

if __name__ == '__main__':
    print("고급 가계부 서버 시작 중...")
    print("서비스: 손익관리 개념의 스마트 가계부")
    print("접속: http://localhost:5003")
    print("API: http://localhost:5003/api/transactions")
    print("헬스체크: http://localhost:5003/health")
    print("-" * 50)
    
    # 오프라인 테스트 모드
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--test':
        print("오프라인 테스트 모드 실행 중...")
        test_smart_ledger()
    else:
        app.run(
            host='0.0.0.0',
            port=5003,
            debug=True,
            threaded=True
        )
