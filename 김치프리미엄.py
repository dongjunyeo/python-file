import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# 1. 추가 데이터 다운로드 (비트코인 달러 가격, 원달러 환율)
tickers = ['BTC-KRW', 'BTC-USD', 'KRW=X'] # KRW=X는 환율 데이터
print("데이터 다운로드 중... (김치 프리미엄 계산용)")
data = yf.download(tickers, start="2021-01-01", end="2025-12-31", auto_adjust=False)

# 2. 데이터 정리 (컬럼 추출)
try:
    # 멀티인덱스 컬럼 처리 (yfinance 버전에 따라 다를 수 있음)
    if isinstance(data.columns, pd.MultiIndex):
        # 'Adj Close'나 'Close' 중 있는 것 선택
        price_col = 'Adj Close' if 'Adj Close' in data.columns else 'Close'
        df = data[price_col].copy()
    else:
        df = data.copy()

    # 결측치 제거
    df = df.dropna()

    # 3. 김치 프리미엄 계산 공식
    # 이론가(KRW) = 글로벌시세($) * 환율(₩)
    df['Theoretical_Price'] = df['BTC-USD'] * df['KRW=X']
    
    # 프리미엄(%) = (한국시장가 - 이론가) / 이론가 * 100
    df['Kimchi_Premium'] = ((df['BTC-KRW'] - df['Theoretical_Price']) / df['Theoretical_Price']) * 100

    # 4. 시각화 (그래프 그리기)
    plt.figure(figsize=(12, 6))
    
    # 프리미엄 추이
    plt.plot(df.index, df['Kimchi_Premium'], label='Kimchi Premium (%)', color='orange', linewidth=1)
    
    # 기준선 (0% 및 5% 과열권)
    plt.axhline(0, color='black', linestyle='--', alpha=0.5)
    plt.axhline(5, color='red', linestyle=':', label='Overheated (>5%)')
    
    plt.title("Bitcoin Kimchi Premium Analysis (2021-2025)")
    plt.ylabel("Premium (%)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 파일 저장
    plt.savefig('kimchi_premium_analysis.png')
    print("✅ 김치 프리미엄 그래프 저장 완료: kimchi_premium_analysis.png")
    
    # 통계 출력
    print("\n[김치 프리미엄 통계 요약]")
    print(df['Kimchi_Premium'].describe())

except Exception as e:
    print(f"오류 발생: {e}")
    print("데이터 컬럼명 확인이 필요합니다:", data.columns)