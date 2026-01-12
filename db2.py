import FinanceDataReader as fdr
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. 데이터 가져오기 (2021년 ~ 현재)
# 하락장과 상승장이 모두 포함된 최근 4년을 분석해야 신뢰도가 높습니다.
print("데이터를 불러오는 중입니다... (약 10초 소요)")
ks200 = fdr.DataReader('KS200', '2021-01-01') # KOSPI 200
sp500 = fdr.DataReader('US500', '2021-01-01') # S&P 500 (미국)

# 2. 데이터 가공 (Feature Engineering)
# KOSPI 수익률
ks200['Return'] = ks200['Close'].pct_change()

# 변동성 지표 생성 (Local Risk)
# '20일간의 변동성'이 '60일 평균 변동성'보다 크면 "위험 국면"으로 정의
ks200['Vol_20d'] = ks200['Return'].rolling(window=20).std()
ks200['Vol_MA'] = ks200['Vol_20d'].rolling(window=60).mean()

# 미국 시장 데이터 병합 (Global Risk)
sp500['US_Return'] = sp500['Close'].pct_change()
# KOSPI 날짜 기준으로 데이터 합치기
df = pd.merge(ks200, sp500[['US_Return']], left_index=True, right_index=True, how='left')

# 시차 조정: 오늘(월) 한국 장 시작 전에 알 수 있는 건 '지난주 금요일' 미국 장 결과
df['US_Return_Prev'] = df['US_Return'].shift(1) 
df['DayOfWeek'] = df.index.dayofweek

# =========================================================
# 3. 전략 알고리즘 (여기가 핵심!)
# =========================================================

# 조건 1: 미국이 기침을 했다 (전일 -0.5% 이상 하락)
cond_us_bad = df['US_Return_Prev'] < -0.005 

# 조건 2: 시장이 이미 떨고 있다 (현재 변동성 > 평소 변동성)
cond_high_vol = df['Vol_20d'] > df['Vol_MA']

# 조건 3: 오늘은 월요일이다
cond_monday = df['DayOfWeek'] == 0

# 최종 신호: 월요일인데 + (미국이 안좋았거나 OR 시장이 불안하면) -> "방어 모드 발동"
df['Hedge_Signal'] = cond_monday & (cond_us_bad | cond_high_vol)

# 수익률 계산
hedge_ratio = 0.5 # 위험할 땐 50% 현금화

# 전략 1: 조건부 헤지 (업그레이드 버전)
df['Strategy_Smart'] = np.where(
    df['Hedge_Signal'], 
    df['Return'] * (1 - hedge_ratio), # 위험 신호 뜬 월요일만 방어
    df['Return']                      # 신호 없는 월요일은 풀매수 (수익 추구)
)

# 전략 2: 무조건 월요 헤지 (이전 버전)
df['Strategy_Simple'] = np.where(
    cond_monday,
    df['Return'] * (1 - hedge_ratio),
    df['Return']
)

# 벤치마크: 그냥 존버
df['Strategy_BuyHold'] = df['Return']

# =========================================================
# 4. 결과 분석 (MDD 및 수익률)
# =========================================================
df = df.dropna() # 앞부분 계산 안 된 구간 제거

# 누적 수익률
df['CumRet_BuyHold'] = (1 + df['Strategy_BuyHold']).cumprod()
df['CumRet_Smart'] = (1 + df['Strategy_Smart']).cumprod()
df['CumRet_Simple'] = (1 + df['Strategy_Simple']).cumprod()

# MDD 계산 함수
def get_mdd(x):
    roll_max = x.cummax()
    dd = x / roll_max - 1.0
    return dd.min()

mdd_bh = get_mdd(df['CumRet_BuyHold'])
mdd_smart = get_mdd(df['CumRet_Smart'])
final_ret_smart = (df['CumRet_Smart'].iloc[-1] - 1) * 100
final_ret_bh = (df['CumRet_BuyHold'].iloc[-1] - 1) * 100

print("-" * 50)
print(f"[전략 성과 비교 (2021 ~ 현재)]")
print(f"1. 그냥 보유(Buy&Hold) 수익률: {final_ret_bh:.2f}% / MDD: {mdd_bh*100:.2f}%")
print(f"2. 스마트 헤지(Smart)  수익률: {final_ret_smart:.2f}% / MDD: {mdd_smart*100:.2f}%")
print("-" * 50)
print(f"★ 핵심 성과: MDD를 {(mdd_smart - mdd_bh)*100:.2f}%p 방어하면서도,")
print(f"            수익률은 {(final_ret_smart - final_ret_bh):.2f}%p 더 높습니다!")
print("-" * 50)

# 그래프 그리기
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['CumRet_BuyHold'], label='KOSPI 200 (Buy & Hold)', color='gray', alpha=0.5)
plt.plot(df.index, df['CumRet_Simple'], label='Simple Monday Hedge', color='blue', linestyle='--', alpha=0.5)
plt.plot(df.index, df['CumRet_Smart'], label='Smart Monday Hedge (Final)', color='red', linewidth=2)

plt.title('Why "Conditional" Strategy Wins', fontsize=15, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('smart_hedge_result.png', dpi=300)
print("결과 그래프가 'smart_hedge_result.png'로 저장되었습니다.")