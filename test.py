import yfinance as yf
import pandas as pd
import numpy as np

# 1. 데이터 다운로드 (주식: 코스피, 채권: 국고채 10년 ETF)
tickers = ['^KS11', '148070.KS']
data = yf.download(tickers, start="2021-01-01", end="2025-12-31", auto_adjust=False)

# 2. 데이터 전처리 (수정 종가 사용)
try:
    df = data['Adj Close']
except KeyError:
    df = data['Close']

df.fillna(method='ffill', inplace=True) # 결측치 보정
returns = df.pct_change().dropna()
returns.columns = ['Bond', 'Stock'] # 순서 확인 필요 (알파벳순일 수 있음)

# 3. 60/40 포트폴리오 구성
# 주식 60%, 채권 40%
returns['Traditional_6040'] = returns['Stock'] * 0.6 + returns['Bond'] * 0.4

# 4. 성과 분석 (MDD, CAGR)
def analyze_performance(series):
    # 누적 수익률
    wealth = (1 + series).cumprod()
    
    # CAGR (연평균 수익률)
    total_ret = wealth.iloc[-1] - 1
    cagr = (1 + total_ret) ** (365 / len(series)) - 1
    
    # MDD (최대 낙폭)
    peak = wealth.expanding().max()
    dd = (wealth - peak) / peak
    mdd = dd.min()
    
    return cagr, mdd

cagr, mdd = analyze_performance(returns['Traditional_6040'])

print(f"=== 전통적 60/40 전략 성과 ===")
print(f"연수익률 (CAGR): {cagr*100:.2f}%")
print(f"최대 낙폭 (MDD): {mdd*100:.2f}%")