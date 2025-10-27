#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WebTools Hub - 통합 실행 스크립트
모든 웹 도구를 통합하여 실행하는 메인 서버

Author: WebTools Hub
Version: 1.0
"""

from flask import Flask, render_template_string, request, jsonify, redirect, url_for
import json
from datetime import datetime
import subprocess
import threading
import time
import os
import signal
import sys

app = Flask(__name__)

# HTML 템플릿
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WebTools Hub - 실생활 유용한 웹 도구 모음</title>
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
            transition: all 0.3s ease;
        }
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.15);
        }
        .card-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 15px 15px 0 0 !important;
            padding: 1.5rem;
        }
        .tool-card {
            border: none;
            border-radius: 15px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
            height: 100%;
        }
        .tool-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 25px rgba(0,0,0,0.15);
        }
        .tool-icon {
            width: 80px;
            height: 80px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 1rem;
        }
        .tool-icon i {
            font-size: 2rem;
            color: white;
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
        .status-badge {
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 600;
        }
        .status-running {
            background: #10b981;
            color: white;
        }
        .status-stopped {
            background: #ef4444;
            color: white;
        }
        .hero-section {
            background: rgba(255,255,255,0.1);
            border-radius: 20px;
            padding: 3rem;
            margin-bottom: 3rem;
            text-align: center;
            color: white;
        }
        .hero-title {
            font-size: 3rem;
            font-weight: 700;
            margin-bottom: 1rem;
        }
        .hero-description {
            font-size: 1.2rem;
            opacity: 0.9;
            margin-bottom: 2rem;
        }
        .feature-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
            margin-top: 2rem;
        }
        .stats-section {
            background: rgba(255,255,255,0.1);
            border-radius: 15px;
            padding: 2rem;
            margin: 2rem 0;
            color: white;
        }
        .stat-item {
            text-align: center;
        }
        .stat-number {
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }
        .stat-label {
            font-size: 1rem;
            opacity: 0.9;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Hero Section -->
        <div class="hero-section">
            <h1 class="hero-title">
                <i class="fas fa-tools me-3"></i>WebTools Hub
            </h1>
            <p class="hero-description">
                실생활에 유용한 다양한 웹 기반 도구들을 무료로 제공합니다.<br>
                간편하고 빠르게 원하는 결과를 얻어보세요.
            </p>
            <div class="row">
                <div class="col-md-4">
                    <div class="stat-item">
                        <div class="stat-number">4</div>
                        <div class="stat-label">무료 도구</div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="stat-item">
                        <div class="stat-number">100%</div>
                        <div class="stat-label">무료 사용</div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="stat-item">
                        <div class="stat-number">24/7</div>
                        <div class="stat-label">언제든 이용</div>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Tools Grid -->
        <div class="feature-grid">
            <!-- 환율 차익계산기 -->
            <div class="card tool-card">
                <div class="card-body text-center">
                    <div class="tool-icon">
                        <i class="fas fa-exchange-alt"></i>
                    </div>
                    <h4 class="card-title">환율 차익계산기</h4>
                    <p class="card-text">
                        달러/한화 환율을 이용한 차익거래 수익을 계산합니다.
                        매수/매도 가격과 환율을 입력하면 수익률을 자동으로 계산해드립니다.
                    </p>
                    <div class="mb-3">
                        <span class="status-badge {{ 'status-running' if services.forex_calculator else 'status-stopped' }}">
                            {{ '실행 중' if services.forex_calculator else '중지됨' }}
                        </span>
                    </div>
                    <a href="http://localhost:5000" target="_blank" class="btn btn-primary">
                        <i class="fas fa-external-link-alt me-2"></i>사용하기
                    </a>
                </div>
            </div>
            
            <!-- ETF/주식 투자수익 관리 -->
            <div class="card tool-card">
                <div class="card-body text-center">
                    <div class="tool-icon">
                        <i class="fas fa-chart-line"></i>
                    </div>
                    <h4 class="card-title">ETF/주식 투자수익 관리</h4>
                    <p class="card-text">
                        여러 종목의 투자 수익을 한눈에 관리하고 분석합니다.
                        포트폴리오 성과를 실시간으로 추적할 수 있습니다.
                    </p>
                    <div class="mb-3">
                        <span class="status-badge {{ 'status-running' if services.investment_tracker else 'status-stopped' }}">
                            {{ '실행 중' if services.investment_tracker else '중지됨' }}
                        </span>
                    </div>
                    <a href="http://localhost:5001" target="_blank" class="btn btn-primary">
                        <i class="fas fa-external-link-alt me-2"></i>사용하기
                    </a>
                </div>
            </div>
            
            <!-- 적립식 투자수익 관리 -->
            <div class="card tool-card">
                <div class="card-body text-center">
                    <div class="tool-icon">
                        <i class="fas fa-piggy-bank"></i>
                    </div>
                    <h4 class="card-title">적립식 투자수익 관리</h4>
                    <p class="card-text">
                        정기적으로 투자하는 적립식 투자의 수익을 체계적으로 관리합니다.
                        평균 매수가와 총 수익률을 계산해드립니다.
                    </p>
                    <div class="mb-3">
                        <span class="status-badge {{ 'status-running' if services.dca_tracker else 'status-stopped' }}">
                            {{ '실행 중' if services.dca_tracker else '중지됨' }}
                        </span>
                    </div>
                    <a href="http://localhost:5002" target="_blank" class="btn btn-primary">
                        <i class="fas fa-external-link-alt me-2"></i>사용하기
                    </a>
                </div>
            </div>
            
            <!-- 고급 가계부 -->
            <div class="card tool-card">
                <div class="card-body text-center">
                    <div class="tool-icon">
                        <i class="fas fa-wallet"></i>
                    </div>
                    <h4 class="card-title">고급 가계부</h4>
                    <p class="card-text">
                        손익관리 개념의 스마트 가계부입니다.
                        수입/지출을 체계적으로 관리하고 분석할 수 있습니다.
                    </p>
                    <div class="mb-3">
                        <span class="status-badge {{ 'status-running' if services.smart_ledger else 'status-stopped' }}">
                            {{ '실행 중' if services.smart_ledger else '중지됨' }}
                        </span>
                    </div>
                    <a href="http://localhost:5003" target="_blank" class="btn btn-primary">
                        <i class="fas fa-external-link-alt me-2"></i>사용하기
                    </a>
                </div>
            </div>
        </div>
        
        <!-- Service Management -->
        <div class="card">
            <div class="card-header">
                <h4><i class="fas fa-cogs me-2"></i>서비스 관리</h4>
            </div>
            <div class="card-body">
                <div class="row">
                    <div class="col-md-6">
                        <h5>서비스 상태</h5>
                        <ul class="list-group list-group-flush">
                            <li class="list-group-item d-flex justify-content-between align-items-center">
                                환율 차익계산기
                                <span class="status-badge {{ 'status-running' if services.forex_calculator else 'status-stopped' }}">
                                    {{ '실행 중' if services.forex_calculator else '중지됨' }}
                                </span>
                            </li>
                            <li class="list-group-item d-flex justify-content-between align-items-center">
                                ETF/주식 투자수익 관리
                                <span class="status-badge {{ 'status-running' if services.investment_tracker else 'status-stopped' }}">
                                    {{ '실행 중' if services.investment_tracker else '중지됨' }}
                                </span>
                            </li>
                            <li class="list-group-item d-flex justify-content-between align-items-center">
                                적립식 투자수익 관리
                                <span class="status-badge {{ 'status-running' if services.dca_tracker else 'status-stopped' }}">
                                    {{ '실행 중' if services.dca_tracker else '중지됨' }}
                                </span>
                            </li>
                            <li class="list-group-item d-flex justify-content-between align-items-center">
                                고급 가계부
                                <span class="status-badge {{ 'status-running' if services.smart_ledger else 'status-stopped' }}">
                                    {{ '실행 중' if services.smart_ledger else '중지됨' }}
                                </span>
                            </li>
                        </ul>
                    </div>
                    <div class="col-md-6">
                        <h5>서비스 제어</h5>
                        <div class="d-grid gap-2">
                            <button class="btn btn-success" onclick="startAllServices()">
                                <i class="fas fa-play me-2"></i>모든 서비스 시작
                            </button>
                            <button class="btn btn-danger" onclick="stopAllServices()">
                                <i class="fas fa-stop me-2"></i>모든 서비스 중지
                            </button>
                            <button class="btn btn-primary" onclick="refreshStatus()">
                                <i class="fas fa-sync me-2"></i>상태 새로고침
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Information -->
        <div class="card">
            <div class="card-body">
                <h5><i class="fas fa-info-circle me-2"></i>사용 방법</h5>
                <ol class="mb-0">
                    <li><strong>서비스 시작</strong>: 각 도구를 사용하려면 먼저 해당 서비스를 시작해야 합니다.</li>
                    <li><strong>도구 사용</strong>: "사용하기" 버튼을 클릭하여 각 도구에 접근할 수 있습니다.</li>
                    <li><strong>데이터 보존</strong>: 현재는 메모리에만 데이터가 저장되므로 서비스를 재시작하면 데이터가 초기화됩니다.</li>
                    <li><strong>API 사용</strong>: 각 도구는 REST API도 제공하므로 프로그래밍 방식으로도 사용할 수 있습니다.</li>
                </ol>
            </div>
        </div>
    </div>
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        function startAllServices() {
            fetch('/api/services/start', {method: 'POST'})
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        alert('모든 서비스가 시작되었습니다.');
                        setTimeout(() => location.reload(), 1000);
                    } else {
                        alert('서비스 시작 중 오류가 발생했습니다: ' + data.error);
                    }
                });
        }
        
        function stopAllServices() {
            fetch('/api/services/stop', {method: 'POST'})
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        alert('모든 서비스가 중지되었습니다.');
                        setTimeout(() => location.reload(), 1000);
                    } else {
                        alert('서비스 중지 중 오류가 발생했습니다: ' + data.error);
                    }
                });
        }
        
        function refreshStatus() {
            location.reload();
        }
        
        // 자동 상태 새로고침 (30초마다)
        setInterval(() => {
            fetch('/api/services/status')
                .then(response => response.json())
                .then(data => {
                    // 상태 업데이트 로직 (필요시 구현)
                });
        }, 30000);
    </script>
</body>
</html>
"""

class ServiceManager:
    """서비스 관리 클래스"""
    def __init__(self):
        self.services = {
            'forex_calculator': {'port': 5000, 'process': None, 'running': False},
            'investment_tracker': {'port': 5001, 'process': None, 'running': False},
            'dca_tracker': {'port': 5002, 'process': None, 'running': False},
            'smart_ledger': {'port': 5003, 'process': None, 'running': False}
        }
        self.start_services()
    
    def start_services(self):
        """모든 서비스 시작"""
        for service_name, config in self.services.items():
            if not config['running']:
                self.start_service(service_name)
    
    def start_service(self, service_name):
        """개별 서비스 시작"""
        try:
            config = self.services[service_name]
            if config['running']:
                return True
            
            # 서비스 파일 경로
            service_file = f"{service_name}.py"
            
            # 프로세스 시작
            process = subprocess.Popen([
                sys.executable, service_file
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            config['process'] = process
            config['running'] = True
            
            print(f"✅ {service_name} 서비스가 시작되었습니다. (포트: {config['port']})")
            return True
            
        except Exception as e:
            print(f"❌ {service_name} 서비스 시작 실패: {str(e)}")
            return False
    
    def stop_service(self, service_name):
        """개별 서비스 중지"""
        try:
            config = self.services[service_name]
            if not config['running']:
                return True
            
            if config['process']:
                config['process'].terminate()
                config['process'].wait(timeout=5)
            
            config['process'] = None
            config['running'] = False
            
            print(f"🛑 {service_name} 서비스가 중지되었습니다.")
            return True
            
        except Exception as e:
            print(f"❌ {service_name} 서비스 중지 실패: {str(e)}")
            return False
    
    def stop_all_services(self):
        """모든 서비스 중지"""
        for service_name in self.services.keys():
            self.stop_service(service_name)
    
    def get_status(self):
        """서비스 상태 반환"""
        status = {}
        for service_name, config in self.services.items():
            status[service_name] = config['running']
        return status
    
    def check_service_health(self, service_name):
        """서비스 헬스 체크"""
        try:
            import requests
            config = self.services[service_name]
            response = requests.get(f"http://localhost:{config['port']}/health", timeout=5)
            return response.status_code == 200
        except:
            return False

# 전역 서비스 관리자
service_manager = ServiceManager()

@app.route('/')
def index():
    """메인 페이지"""
    services_status = service_manager.get_status()
    return render_template_string(HTML_TEMPLATE, services=services_status)

@app.route('/api/services/status')
def api_get_status():
    """서비스 상태 API"""
    return jsonify({
        'success': True,
        'services': service_manager.get_status(),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/services/start', methods=['POST'])
def api_start_services():
    """서비스 시작 API"""
    try:
        service_manager.start_services()
        return jsonify({
            'success': True,
            'message': '모든 서비스가 시작되었습니다.',
            'services': service_manager.get_status(),
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        })

@app.route('/api/services/stop', methods=['POST'])
def api_stop_services():
    """서비스 중지 API"""
    try:
        service_manager.stop_all_services()
        return jsonify({
            'success': True,
            'message': '모든 서비스가 중지되었습니다.',
            'services': service_manager.get_status(),
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        })

@app.route('/health')
def health_check():
    """헬스 체크 엔드포인트"""
    return jsonify({
        'status': 'healthy',
        'service': 'WebTools Hub Main Server',
        'version': '1.0',
        'services': service_manager.get_status(),
        'timestamp': datetime.now().isoformat()
    })

def signal_handler(sig, frame):
    """시그널 핸들러"""
    print("\n🛑 서버 종료 중...")
    service_manager.stop_all_services()
    sys.exit(0)

if __name__ == '__main__':
    # 시그널 핸들러 등록
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    print("🚀 WebTools Hub 메인 서버 시작 중...")
    print("📊 서비스: 실생활 유용한 웹 도구 모음")
    print("🌐 접속: http://localhost:5004")
    print("🔧 API: http://localhost:5004/api/services")
    print("❤️  헬스체크: http://localhost:5004/health")
    print("-" * 50)
    print("📋 사용 가능한 도구:")
    print("   • 환율 차익계산기: http://localhost:5000")
    print("   • ETF/주식 투자수익 관리: http://localhost:5001")
    print("   • 적립식 투자수익 관리: http://localhost:5002")
    print("   • 고급 가계부: http://localhost:5003")
    print("-" * 50)
    
    try:
        app.run(
            host='0.0.0.0',
            port=5004,
            debug=False,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n🛑 서버 종료 중...")
        service_manager.stop_all_services()
        sys.exit(0)
