#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WebTools Hub - 실행 스크립트
모든 웹 도구를 쉽게 실행할 수 있는 배치 스크립트

Author: WebTools Hub
Version: 1.0
"""

import subprocess
import sys
import time
import os
import signal
from pathlib import Path

def print_banner():
    """배너 출력"""
    print("=" * 60)
    print("🚀 WebTools Hub - 실생활 유용한 웹 도구 모음")
    print("=" * 60)
    print("📊 제공 도구:")
    print("   • 환율 차익계산기 (포트: 5000)")
    print("   • ETF/주식 투자수익 관리 (포트: 5001)")
    print("   • 적립식 투자수익 관리 (포트: 5002)")
    print("   • 고급 가계부 (포트: 5003)")
    print("   • 통합 관리 서버 (포트: 5004)")
    print("=" * 60)

def check_dependencies():
    """의존성 확인"""
    print("🔍 의존성 확인 중...")
    
    required_modules = ['flask', 'requests']
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} 설치됨")
        except ImportError:
            missing_modules.append(module)
            print(f"❌ {module} 누락")
    
    if missing_modules:
        print(f"\n📦 누락된 모듈 설치 중: {', '.join(missing_modules)}")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_modules)
            print("✅ 모든 의존성이 설치되었습니다.")
        except subprocess.CalledProcessError:
            print("❌ 의존성 설치 실패. 수동으로 설치해주세요:")
            print(f"   pip install {' '.join(missing_modules)}")
            return False
    
    return True

def start_service(service_name, port):
    """개별 서비스 시작"""
    service_file = f"{service_name}.py"
    
    if not os.path.exists(service_file):
        print(f"❌ {service_file} 파일을 찾을 수 없습니다.")
        return None
    
    try:
        print(f"🚀 {service_name} 서비스 시작 중... (포트: {port})")
        process = subprocess.Popen([
            sys.executable, service_file
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # 서비스 시작 대기
        time.sleep(2)
        
        if process.poll() is None:
            print(f"✅ {service_name} 서비스가 성공적으로 시작되었습니다.")
            return process
        else:
            print(f"❌ {service_name} 서비스 시작 실패")
            return None
            
    except Exception as e:
        print(f"❌ {service_name} 서비스 시작 중 오류: {str(e)}")
        return None

def start_all_services():
    """모든 서비스 시작"""
    services = [
        ('forex_calculator', 5000),
        ('investment_tracker', 5001),
        ('dca_tracker', 5002),
        ('smart_ledger', 5003),
        ('main_server', 5004)
    ]
    
    processes = []
    
    for service_name, port in services:
        process = start_service(service_name, port)
        if process:
            processes.append((service_name, process))
        time.sleep(1)  # 서비스 간 시작 간격
    
    return processes

def monitor_services(processes):
    """서비스 모니터링"""
    print("\n📊 서비스 모니터링 시작...")
    print("💡 Ctrl+C를 눌러 모든 서비스를 중지할 수 있습니다.")
    print("🌐 통합 관리 서버: http://localhost:5004")
    print("-" * 60)
    
    try:
        while True:
            time.sleep(10)
            
            # 서비스 상태 확인
            running_services = []
            for service_name, process in processes:
                if process.poll() is None:
                    running_services.append(service_name)
                else:
                    print(f"⚠️  {service_name} 서비스가 중지되었습니다.")
            
            if not running_services:
                print("❌ 모든 서비스가 중지되었습니다.")
                break
                
    except KeyboardInterrupt:
        print("\n🛑 서비스 중지 중...")
        stop_all_services(processes)

def stop_all_services(processes):
    """모든 서비스 중지"""
    print("🛑 모든 서비스 중지 중...")
    
    for service_name, process in processes:
        try:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=5)
                print(f"✅ {service_name} 서비스가 중지되었습니다.")
        except subprocess.TimeoutExpired:
            process.kill()
            print(f"🔪 {service_name} 서비스가 강제 종료되었습니다.")
        except Exception as e:
            print(f"❌ {service_name} 서비스 중지 중 오류: {str(e)}")

def test_all_tools():
    """모든 도구 오프라인 테스트"""
    print_banner()
    print("\n🧪 오프라인 테스트 모드")
    print("="*60)
    
    tools = [
        ("환율 차익계산기", "forex_calculator.py"),
        ("ETF/주식 투자수익 관리", "investment_tracker.py"),
        ("적립식 투자수익 관리", "dca_tracker.py"),
        ("고급 가계부", "smart_ledger.py")
    ]
    
    print("\n📋 테스트할 도구들:")
    for i, (name, file) in enumerate(tools, 1):
        print(f"  {i}. {name}")
    
    print("\n" + "="*60)
    
    for i, (name, file) in enumerate(tools, 1):
        print(f"\n🔧 테스트 {i}/{len(tools)}: {name}")
        print("-" * 40)
        
        try:
            # 각 도구를 오프라인 테스트 모드로 실행
            result = subprocess.run([
                sys.executable, file, '--test'
            ], capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                print(f"✅ {name} 테스트 성공!")
                # 출력의 마지막 몇 줄만 표시
                output_lines = result.stdout.strip().split('\n')
                if len(output_lines) > 5:
                    print("📊 테스트 결과 요약:")
                    for line in output_lines[-5:]:
                        if line.strip():
                            print(f"   {line}")
                else:
                    print("📊 테스트 결과:")
                    for line in output_lines:
                        if line.strip():
                            print(f"   {line}")
            else:
                print(f"❌ {name} 테스트 실패!")
                print(f"오류: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            print(f"⏰ {name} 테스트 시간 초과 (30초)")
        except Exception as e:
            print(f"❌ {name} 테스트 중 오류: {str(e)}")
        
        print("-" * 40)
    
    print("\n" + "="*60)
    print("🎉 모든 도구 오프라인 테스트 완료!")
    print("="*60)
    
    # 사용자 선택
    while True:
        try:
            print("\n🎮 추가 옵션:")
            print("1. 개별 도구 테스트")
            print("2. 웹 서버 모드로 실행")
            print("3. 종료")
            
            choice = input("\n선택하세요 (1-3): ").strip()
            
            if choice == '1':
                test_individual_tool()
            elif choice == '2':
                main()
                break
            elif choice == '3':
                print("👋 테스트를 종료합니다.")
                break
            else:
                print("❌ 올바른 선택을 입력해주세요.")
                
        except KeyboardInterrupt:
            print("\n\n👋 테스트를 종료합니다.")
            break

def test_individual_tool():
    """개별 도구 테스트"""
    tools = [
        ("환율 차익계산기", "forex_calculator.py"),
        ("ETF/주식 투자수익 관리", "investment_tracker.py"),
        ("적립식 투자수익 관리", "dca_tracker.py"),
        ("고급 가계부", "smart_ledger.py")
    ]
    
    print("\n📋 개별 도구 테스트")
    print("-" * 30)
    
    for i, (name, file) in enumerate(tools, 1):
        print(f"{i}. {name}")
    
    try:
        choice = int(input("\n테스트할 도구 번호를 선택하세요: ")) - 1
        
        if 0 <= choice < len(tools):
            name, file = tools[choice]
            print(f"\n🔧 {name} 테스트 시작...")
            
            # 선택한 도구를 오프라인 테스트 모드로 실행
            subprocess.run([sys.executable, file, '--test'])
        else:
            print("❌ 올바른 번호를 선택해주세요.")
            
    except ValueError:
        print("❌ 숫자를 입력해주세요.")
    except KeyboardInterrupt:
        print("\n👋 테스트를 중단합니다.")

def main():
    """메인 함수"""
    print_banner()
    
    # 명령행 인수 확인
    if len(sys.argv) > 1:
        if sys.argv[1] == '--test':
            test_all_tools()
            return
        elif sys.argv[1] == '--help':
            print_help()
            return
    
    # 의존성 확인
    if not check_dependencies():
        print("❌ 의존성 확인 실패. 프로그램을 종료합니다.")
        return
    
    print("\n🚀 모든 서비스 시작 중...")
    
    # 모든 서비스 시작
    processes = start_all_services()
    
    if not processes:
        print("❌ 시작된 서비스가 없습니다. 프로그램을 종료합니다.")
        return
    
    print(f"\n✅ {len(processes)}개 서비스가 성공적으로 시작되었습니다.")
    
    # 서비스 모니터링
    monitor_services(processes)
    
    print("👋 WebTools Hub를 이용해주셔서 감사합니다!")

def print_help():
    """도움말 출력"""
    print("WebTools Hub - 실행 스크립트")
    print("="*40)
    print("\n사용법:")
    print("  python run_webtools.py           # 웹 서버 모드로 실행")
    print("  python run_webtools.py --test    # 오프라인 테스트 모드")
    print("  python run_webtools.py --help    # 도움말 표시")
    print("\n옵션:")
    print("  --test    모든 도구를 오프라인에서 테스트")
    print("  --help    이 도움말을 표시")
    print("\n개별 도구 테스트:")
    print("  python forex_calculator.py --test")
    print("  python investment_tracker.py --test")
    print("  python dca_tracker.py --test")
    print("  python smart_ledger.py --test")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 프로그램이 종료되었습니다.")
    except Exception as e:
        print(f"❌ 예상치 못한 오류가 발생했습니다: {str(e)}")
        sys.exit(1)
