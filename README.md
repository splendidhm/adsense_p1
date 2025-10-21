# WebTools Hub - 실생활 유용한 웹 도구 모음

구글 애드센스를 통한 수익 창출을 위한 웹사이트 프로토타입입니다.

## 🚀 프로젝트 개요

WebTools Hub는 일상생활에서 자주 사용하는 다양한 계산기와 변환 도구들을 하나의 플랫폼에서 제공하는 웹사이트입니다. 사용자들이 복잡한 설치 과정 없이 브라우저에서 바로 필요한 도구를 사용할 수 있도록 설계되었습니다.

## ✨ 주요 특징

- **현대적인 디자인**: 최신 웹 트렌드를 반영한 깔끔하고 임팩트 있는 UI/UX
- **완전 반응형**: 모든 기기에서 완벽하게 작동하는 모바일 최적화
- **빠른 성능**: 최적화된 코드로 빠른 로딩과 즉시 결과 제공
- **애드센스 최적화**: 수익 창출을 위한 광고 영역 배치
- **SEO 친화적**: 검색 엔진 최적화를 위한 메타 태그 및 구조화된 마크업

## 🛠️ 기술 스택

- **HTML5**: 시맨틱 마크업
- **CSS3**: 최신 CSS 기능 활용 (Grid, Flexbox, Custom Properties, Animations)
- **JavaScript (ES6+)**: 인터랙티브 기능 및 성능 최적화
- **Font Awesome**: 아이콘 라이브러리
- **Google Fonts**: Inter 폰트 패밀리

## 📁 프로젝트 구조

```
adsense_p1/
├── index.html          # 메인 HTML 파일
├── styles.css          # CSS 스타일시트
├── script.js           # JavaScript 기능
└── README.md           # 프로젝트 문서
```

## 🎨 디자인 특징

### 색상 팔레트
- **Primary**: #6366f1 (인디고)
- **Secondary**: #f59e0b (앰버)
- **Accent**: #10b981 (에메랄드)
- **Text**: #1f2937 (그레이-900)

### 주요 컴포넌트
- **네비게이션**: 고정형 헤더 with 블러 효과
- **히어로 섹션**: 그라데이션 배경 with 플로팅 카드 애니메이션
- **도구 카드**: 호버 효과와 그라데이션 보더
- **광고 영역**: 애드센스 최적화된 배치
- **푸터**: 소셜 링크와 정책 링크

## 📱 반응형 디자인

- **Desktop**: 1200px+ (풀 레이아웃)
- **Tablet**: 768px - 1199px (그리드 조정)
- **Mobile**: 480px - 767px (단일 컬럼)
- **Small Mobile**: < 480px (컴팩트 레이아웃)

## 🎯 애드센스 최적화

1. **광고 배치**: 콘텐츠 사이사이 자연스러운 광고 영역
2. **사용자 경험**: 광고가 콘텐츠를 방해하지 않도록 설계
3. **클릭률 최적화**: 시각적으로 눈에 띄지만 방해되지 않는 위치

## 🚀 실행 방법

1. 프로젝트 폴더로 이동
```bash
cd C:\cursor\adsense_p1
```

2. 웹 서버 실행 (선택사항)
```bash
# Python 3
python -m http.server 8000

# Node.js (http-server 설치 필요)
npx http-server

# 또는 브라우저에서 직접 index.html 열기
```

3. 브라우저에서 `http://localhost:8000` 접속

## 📈 향후 개발 계획

### Phase 1: 기본 도구 구현
- [ ] 고급 계산기
- [ ] 단위 변환기
- [ ] 색상 코드 변환기
- [ ] 시간 계산기
- [ ] BMI 계산기
- [ ] QR 코드 생성기

### Phase 2: 고급 기능
- [ ] 사용자 계정 시스템
- [ ] 즐겨찾기 기능
- [ ] 도구 사용 통계
- [ ] 다국어 지원

### Phase 3: 수익화
- [ ] Google AdSense 연동
- [ ] 프리미엄 도구 (유료)
- [ ] 제휴 마케팅
- [ ] 이메일 뉴스레터

## 🔧 커스터마이징

### 색상 변경
`styles.css` 파일의 `:root` 섹션에서 CSS 변수를 수정하세요:

```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
    /* ... */
}
```

### 폰트 변경
HTML의 Google Fonts 링크를 수정하고 CSS에서 `--font-family` 변수를 업데이트하세요.

### 애드센스 설정
1. Google AdSense 계정 생성
2. 광고 단위 생성
3. HTML의 광고 영역에 광고 코드 삽입

## 📊 성능 최적화

- **이미지 최적화**: WebP 포맷 사용 권장
- **CSS 최적화**: Critical CSS 인라인화
- **JavaScript 최적화**: 코드 분할 및 지연 로딩
- **캐싱**: 적절한 캐시 헤더 설정

## 🤝 기여하기

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## 📞 문의

프로젝트에 대한 문의사항이나 제안사항이 있으시면 언제든 연락주세요.

---

**WebTools Hub** - 실생활에 유용한 웹 도구들을 무료로 제공합니다.

