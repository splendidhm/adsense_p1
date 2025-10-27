// WebTools Hub - 메인 JavaScript 파일
// 동적 도구 로딩 및 관리 시스템

// 전역 변수
let toolsData = [];
let serviceStatus = {};

// 도구 설정 데이터
const TOOLS_CONFIG = {
    forex_calculator: {
        id: 'forex_calculator',
        name: '환율 차익계산기',
        description: '달러/한화 환율을 이용한 차익거래 수익 계산',
        icon: 'fas fa-exchange-alt',
        port: 5000,
        url: 'http://localhost:5000',
        category: '금융',
        status: 'stopped',
        features: ['수익률 계산', '환율 변환', '실시간 분석']
    },
    investment_tracker: {
        id: 'investment_tracker',
        name: 'ETF/주식 투자수익 관리',
        description: '여러 종목의 투자 수익을 한눈에 관리하고 분석',
        icon: 'fas fa-chart-line',
        port: 5001,
        url: 'http://localhost:5001',
        category: '투자',
        status: 'stopped',
        features: ['포트폴리오 관리', '수익률 추적', '차트 분석']
    },
    dca_tracker: {
        id: 'dca_tracker',
        name: '적립식 투자수익 관리',
        description: '정기적으로 투자하는 적립식 투자의 수익을 체계적으로 관리',
        icon: 'fas fa-piggy-bank',
        port: 5002,
        url: 'http://localhost:5002',
        category: '투자',
        status: 'stopped',
        features: ['평균 매수가', '투자 타임라인', '성과 분석']
    },
    smart_ledger: {
        id: 'smart_ledger',
        name: '고급 가계부',
        description: '손익관리 개념의 스마트 가계부',
        icon: 'fas fa-wallet',
        port: 5003,
        url: 'http://localhost:5003',
        category: '가계부',
        status: 'stopped',
        features: ['수입/지출 관리', '카테고리 분석', '월별 트렌드']
    }
};

// 초기화
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    loadTools();
    startStatusMonitoring();
});

// 앱 초기화
function initializeApp() {
    console.log('🚀 WebTools Hub 초기화 중...');
    
    // 도구 데이터 초기화
    toolsData = Object.values(TOOLS_CONFIG);
    
    // 이벤트 리스너 등록
    setupEventListeners();
    
    // 상태 업데이트
    updateServiceStatus();
}

// 이벤트 리스너 설정
function setupEventListeners() {
    // 모바일 네비게이션
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('.nav-menu');
    
    if (hamburger && navMenu) {
        hamburger.addEventListener('click', () => {
            hamburger.classList.toggle('active');
            navMenu.classList.toggle('active');
        });
    }
    
    // 네비게이션 링크
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href').substring(1);
            scrollToSection(targetId);
            
            // 모바일 메뉴 닫기
            hamburger.classList.remove('active');
            navMenu.classList.remove('active');
        });
    });
}

// 섹션으로 스크롤
function scrollToSection(sectionId) {
    const section = document.getElementById(sectionId);
    if (section) {
        section.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

// 도구 로드
function loadTools() {
    const toolsGrid = document.getElementById('toolsGrid');
    if (!toolsGrid) return;
    
    toolsGrid.innerHTML = '';
    
    toolsData.forEach(tool => {
        const toolCard = createToolCard(tool);
        toolsGrid.appendChild(toolCard);
    });
}

// 도구 카드 생성
function createToolCard(tool) {
    const card = document.createElement('div');
    card.className = 'tool-card';
    card.innerHTML = `
        <div class="tool-icon">
            <i class="${tool.icon}"></i>
        </div>
        <h3 class="tool-title">${tool.name}</h3>
        <p class="tool-description">${tool.description}</p>
        <div class="tool-features">
            ${tool.features.map(feature => `<span class="feature-tag">${feature}</span>`).join('')}
        </div>
        <div class="tool-status">
            <span class="status-badge ${tool.status === 'running' ? 'status-running' : 'status-stopped'}">
                ${tool.status === 'running' ? '실행 중' : '중지됨'}
            </span>
        </div>
        <div class="tool-actions">
            <button class="btn btn-primary tool-btn" onclick="openTool('${tool.id}')" ${tool.status !== 'running' ? 'disabled' : ''}>
                <i class="fas fa-external-link-alt me-2"></i>사용하기
            </button>
            <button class="btn btn-secondary tool-btn" onclick="toggleTool('${tool.id}')">
                <i class="fas fa-power-off me-2"></i>${tool.status === 'running' ? '중지' : '시작'}
            </button>
        </div>
    `;
    
    return card;
}

// 도구 열기
function openTool(toolId) {
    const tool = TOOLS_CONFIG[toolId];
    if (tool && tool.status === 'running') {
        window.open(tool.url, '_blank');
    } else {
        showNotification('도구가 실행되지 않았습니다. 먼저 도구를 시작해주세요.', 'warning');
    }
}

// 도구 토글 (시작/중지)
function toggleTool(toolId) {
    const tool = TOOLS_CONFIG[toolId];
    if (!tool) return;
    
    if (tool.status === 'running') {
        stopTool(toolId);
    } else {
        startTool(toolId);
    }
}

// 도구 시작
async function startTool(toolId) {
    const tool = TOOLS_CONFIG[toolId];
    if (!tool) return;
    
    try {
        showNotification(`${tool.name} 시작 중...`, 'info');
        
        // 실제 구현에서는 서버 API를 호출
        const response = await fetch(`/api/tools/${toolId}/start`, {
            method: 'POST'
        });
        
        if (response.ok) {
            tool.status = 'running';
            updateToolCard(toolId);
            showNotification(`${tool.name}이 성공적으로 시작되었습니다.`, 'success');
        } else {
            throw new Error('서비스 시작 실패');
        }
    } catch (error) {
        console.error('도구 시작 오류:', error);
        showNotification(`${tool.name} 시작 중 오류가 발생했습니다.`, 'error');
    }
}

// 도구 중지
async function stopTool(toolId) {
    const tool = TOOLS_CONFIG[toolId];
    if (!tool) return;
    
    try {
        showNotification(`${tool.name} 중지 중...`, 'info');
        
        // 실제 구현에서는 서버 API를 호출
        const response = await fetch(`/api/tools/${toolId}/stop`, {
            method: 'POST'
        });
        
        if (response.ok) {
            tool.status = 'stopped';
            updateToolCard(toolId);
            showNotification(`${tool.name}이 중지되었습니다.`, 'success');
        } else {
            throw new Error('서비스 중지 실패');
        }
    } catch (error) {
        console.error('도구 중지 오류:', error);
        showNotification(`${tool.name} 중지 중 오류가 발생했습니다.`, 'error');
    }
}

// 도구 카드 업데이트
function updateToolCard(toolId) {
    const tool = TOOLS_CONFIG[toolId];
    if (!tool) return;
    
    // 도구 그리드 다시 로드
    loadTools();
    
    // 대시보드 상태 업데이트
    updateServiceStatus();
}

// 모든 도구 시작
async function startAllTools() {
    showNotification('모든 도구 시작 중...', 'info');
    
    const startPromises = Object.keys(TOOLS_CONFIG).map(toolId => startTool(toolId));
    
    try {
        await Promise.all(startPromises);
        showNotification('모든 도구가 성공적으로 시작되었습니다.', 'success');
    } catch (error) {
        console.error('도구 시작 오류:', error);
        showNotification('일부 도구 시작에 실패했습니다.', 'warning');
    }
}

// 모든 도구 중지
async function stopAllTools() {
    showNotification('모든 도구 중지 중...', 'info');
    
    const stopPromises = Object.keys(TOOLS_CONFIG).map(toolId => stopTool(toolId));
    
    try {
        await Promise.all(stopPromises);
        showNotification('모든 도구가 중지되었습니다.', 'success');
    } catch (error) {
        console.error('도구 중지 오류:', error);
        showNotification('일부 도구 중지에 실패했습니다.', 'warning');
    }
}

// 상태 새로고침
function refreshStatus() {
    showNotification('상태 새로고침 중...', 'info');
    updateServiceStatus();
    loadTools();
}

// 서비스 상태 업데이트
async function updateServiceStatus() {
    const serviceStatusDiv = document.getElementById('serviceStatus');
    if (!serviceStatusDiv) return;
    
    try {
        // 실제 구현에서는 서버 API를 호출
        const response = await fetch('/api/services/status');
        const data = await response.json();
        
        if (data.success) {
            serviceStatus = data.services;
            renderServiceStatus();
            updateStats();
        }
    } catch (error) {
        console.error('상태 업데이트 오류:', error);
        // 오프라인 모드로 로컬 상태 표시
        renderServiceStatus();
    }
}

// 서비스 상태 렌더링
function renderServiceStatus() {
    const serviceStatusDiv = document.getElementById('serviceStatus');
    if (!serviceStatusDiv) return;
    
    const statusHtml = Object.entries(TOOLS_CONFIG).map(([toolId, tool]) => {
        const isRunning = tool.status === 'running';
        return `
            <div class="service-item">
                <div class="service-info">
                    <i class="${tool.icon}"></i>
                    <span class="service-name">${tool.name}</span>
                </div>
                <div class="service-status">
                    <span class="status-badge ${isRunning ? 'status-running' : 'status-stopped'}">
                        ${isRunning ? '실행 중' : '중지됨'}
                    </span>
                    <span class="service-port">포트: ${tool.port}</span>
                </div>
            </div>
        `;
    }).join('');
    
    serviceStatusDiv.innerHTML = statusHtml;
}

// 통계 업데이트
function updateStats() {
    const totalTools = Object.keys(TOOLS_CONFIG).length;
    const activeTools = Object.values(TOOLS_CONFIG).filter(tool => tool.status === 'running').length;
    
    document.getElementById('totalTools').textContent = totalTools;
    document.getElementById('activeTools').textContent = activeTools;
    document.getElementById('totalUsers').textContent = Math.floor(Math.random() * 1000) + 100; // 임시 데이터
}

// 상태 모니터링 시작
function startStatusMonitoring() {
    // 30초마다 상태 확인
    setInterval(() => {
        updateServiceStatus();
    }, 30000);
}

// 알림 시스템
function showNotification(message, type = 'info') {
    // 기존 알림 제거
    const existingNotification = document.querySelector('.notification');
    if (existingNotification) {
        existingNotification.remove();
    }
    
    // 알림 요소 생성
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <div class="notification-content">
            <i class="fas fa-${getNotificationIcon(type)}"></i>
            <span>${message}</span>
            <button class="notification-close" onclick="this.parentElement.parentElement.remove()">
                <i class="fas fa-times"></i>
            </button>
        </div>
    `;
    
    // 스타일 적용
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${getNotificationColor(type)};
        color: white;
        padding: 16px 20px;
        border-radius: 8px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        z-index: 10000;
        transform: translateX(100%);
        transition: transform 0.3s ease-in-out;
        max-width: 400px;
    `;
    
    // DOM에 추가
    document.body.appendChild(notification);
    
    // 애니메이션
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // 자동 제거
    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.transform = 'translateX(100%)';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }
    }, 5000);
}

// 알림 아이콘 가져오기
function getNotificationIcon(type) {
    const icons = {
        'success': 'check-circle',
        'error': 'exclamation-circle',
        'warning': 'exclamation-triangle',
        'info': 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// 알림 색상 가져오기
function getNotificationColor(type) {
    const colors = {
        'success': '#10b981',
        'error': '#ef4444',
        'warning': '#f59e0b',
        'info': '#3b82f6'
    };
    return colors[type] || '#3b82f6';
}

// 기존 코드 (호환성 유지)
// Mobile Navigation Toggle
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');

if (hamburger && navMenu) {
    hamburger.addEventListener('click', () => {
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
    });
}

// Close mobile menu when clicking on a link
document.querySelectorAll('.nav-link').forEach(n => n.addEventListener('click', () => {
    if (hamburger && navMenu) {
        hamburger.classList.remove('active');
        navMenu.classList.remove('active');
    }
}));

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Navbar background change on scroll
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.style.background = 'rgba(255, 255, 255, 0.98)';
            navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
        } else {
            navbar.style.background = 'rgba(255, 255, 255, 0.95)';
            navbar.style.boxShadow = 'none';
        }
    }
});

// Intersection Observer for fade-in animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('fade-in-up');
        }
    });
}, observerOptions);

// Observe elements for animation
document.addEventListener('DOMContentLoaded', () => {
    const animatedElements = document.querySelectorAll('.tool-card, .feature-item, .contact-item');
    animatedElements.forEach(el => observer.observe(el));
});

// Form submission handling
const contactForm = document.querySelector('.contact-form');
if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        // Get form data
        const formData = new FormData(contactForm);
        const name = contactForm.querySelector('input[type="text"]').value;
        const email = contactForm.querySelector('input[type="email"]').value;
        const message = contactForm.querySelector('textarea').value;
        
        // Simple validation
        if (!name || !email || !message) {
            showNotification('모든 필드를 입력해주세요.', 'error');
            return;
        }
        
        if (!isValidEmail(email)) {
            showNotification('올바른 이메일 주소를 입력해주세요.', 'error');
            return;
        }
        
        // Simulate form submission
        showNotification('메시지가 성공적으로 전송되었습니다!', 'success');
        contactForm.reset();
    });
}

// Email validation function
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Tool card hover effects
document.querySelectorAll('.tool-card').forEach(card => {
    card.addEventListener('mouseenter', () => {
        card.style.transform = 'translateY(-10px) scale(1.02)';
    });
    
    card.addEventListener('mouseleave', () => {
        card.style.transform = 'translateY(0) scale(1)';
    });
});

// Parallax effect for hero section
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.hero');
    if (hero) {
        const rate = scrolled * -0.5;
        hero.style.transform = `translateY(${rate}px)`;
    }
});

// Loading animation
window.addEventListener('load', () => {
    document.body.classList.add('loaded');
    
    // Animate hero elements
    const heroTitle = document.querySelector('.hero-title');
    const heroDescription = document.querySelector('.hero-description');
    const heroButtons = document.querySelector('.hero-buttons');
    
    if (heroTitle) {
        setTimeout(() => heroTitle.classList.add('fade-in-up'), 200);
    }
    if (heroDescription) {
        setTimeout(() => heroDescription.classList.add('fade-in-up'), 400);
    }
    if (heroButtons) {
        setTimeout(() => heroButtons.classList.add('fade-in-up'), 600);
    }
});

// Keyboard navigation support
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        // Close mobile menu
        if (hamburger && navMenu) {
            hamburger.classList.remove('active');
            navMenu.classList.remove('active');
        }
    }
});

// Lazy loading for images (if any are added later)
const lazyImages = document.querySelectorAll('img[data-src]');
const imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const img = entry.target;
            img.src = img.dataset.src;
            img.classList.remove('lazy');
            imageObserver.unobserve(img);
        }
    });
});

lazyImages.forEach(img => imageObserver.observe(img));

// Performance optimization: Debounce scroll events
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Apply debouncing to scroll events
const debouncedScrollHandler = debounce(() => {
    // Navbar background change
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.style.background = 'rgba(255, 255, 255, 0.98)';
            navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
        } else {
            navbar.style.background = 'rgba(255, 255, 255, 0.95)';
            navbar.style.boxShadow = 'none';
        }
    }
    
    // Parallax effect
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.hero');
    if (hero) {
        const rate = scrolled * -0.3;
        hero.style.transform = `translateY(${rate}px)`;
    }
}, 10);

window.addEventListener('scroll', debouncedScrollHandler);

// Add CSS for notification styles
const style = document.createElement('style');
style.textContent = `
    .notification-content {
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    .notification-content i {
        font-size: 18px;
    }
    
    .notification-close {
        background: none;
        border: none;
        color: white;
        cursor: pointer;
        padding: 0;
        margin-left: auto;
    }
    
    .loaded .hero-title,
    .loaded .hero-description,
    .loaded .hero-buttons {
        opacity: 0;
        transform: translateY(30px);
        transition: all 0.6s ease-out;
    }
    
    .loaded .hero-title.fade-in-up,
    .loaded .hero-description.fade-in-up,
    .loaded .hero-buttons.fade-in-up {
        opacity: 1;
        transform: translateY(0);
    }
    
    .tool-features {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin: 1rem 0;
    }
    
    .feature-tag {
        background: rgba(102, 126, 234, 0.1);
        color: #667eea;
        padding: 0.25rem 0.5rem;
        border-radius: 12px;
        font-size: 0.8rem;
        font-weight: 500;
    }
    
    .tool-status {
        margin: 1rem 0;
        text-align: center;
    }
    
    .tool-actions {
        display: flex;
        gap: 0.5rem;
        margin-top: 1rem;
    }
    
    .tool-btn {
        flex: 1;
        font-size: 0.9rem;
        padding: 0.5rem 1rem;
    }
    
    .dashboard-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 2rem;
        margin-top: 2rem;
    }
    
    .dashboard-card {
        background: white;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        overflow: hidden;
    }
    
    .dashboard-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem 1.5rem;
    }
    
    .dashboard-body {
        padding: 1.5rem;
    }
    
    .service-status {
        display: flex;
        flex-direction: column;
        gap: 1rem;
    }
    
    .service-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.75rem;
        background: #f8f9fa;
        border-radius: 8px;
    }
    
    .service-info {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .service-info i {
        color: #667eea;
    }
    
    .service-name {
        font-weight: 500;
    }
    
    .service-status {
        display: flex;
        flex-direction: column;
        align-items: flex-end;
        gap: 0.25rem;
    }
    
    .service-port {
        font-size: 0.8rem;
        color: #6b7280;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
    }
    
    .control-buttons {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
    }
    
    .control-buttons .btn {
        width: 100%;
    }
`;
document.head.appendChild(style);

