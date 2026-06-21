# KIS Open API - Put-Call Parity Arbitrage Detection

한국투자증권 Open API와 WebSocket을 이용해서 코스피200 선물/옵션 실시간 데이터를 받고, Put-Call Parity 관계를 이용한 아비트라지 기회를 탐지하는 시스템입니다.

---

## Put-Call Parity

동일한 기초자산, 만기, 행사가를 가진 선물(F), 콜옵션(C), 풋옵션(P) 사이에는 다음 관계가 항상 성립해야 합니다.

```
C - P ≈ F - K
```

이 관계가 크게 벗어나면 아비트라지 기회가 발생한 것으로 판단합니다.

---

## 파일 구조

```
kis-auto-trading/
├── token.py              # Access Token, Approval Key 발급
├── websocket_basic.py    # WebSocket 기본 연결 테스트 (삼성전자)
├── put_call_parity.py    # Put-Call Parity 아비트라지 탐지 (메인)
├── requirements.txt
└── .env.example
```

---

## 설치

```bash
pip install -r requirements.txt
```

`.env.example`을 복사해서 `.env` 파일 만들고 키 입력:

```
APP_KEY=발급받은_앱키
APP_SECRET=발급받은_앱시크릿
```

---

## 실행

토큰 발급 확인:
```bash
python token.py
```

WebSocket 연결 테스트:
```bash
python websocket_basic.py
```

아비트라지 탐지 실행:
```bash
python put_call_parity.py
```

출력 예시:
```
F: 367.50 | C: 1.25 | P: 3.80 | C-P: -2.55 | F-K: -2.50 | diff: 0.050
F: 371.00 | C: 2.90 | P: 1.10 | C-P: 1.80 | F-K: 1.00 | diff: 0.800  << 아비트라지 기회! >>
```

---

## 주의사항

- 평일 오전 9:00 ~ 오후 3:30 사이에만 실시간 데이터가 수신됩니다.
- 종목 코드의 만기는 시간이 지나면 변경해야 합니다. ([KRX 정보데이터시스템](https://data.krx.co.kr)에서 확인)
- 실제 주문 기능은 포함되어 있지 않습니다.

---

## 참고

- [KIS Developers](https://apiportal.koreainvestment.com)
- [KIS Open Trading API GitHub](https://github.com/koreainvestment/open-trading-api)

---

by [ahxjn](https://github.com/ahxjn)
