import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. 데이터 불러오기 (research_data.xlsx 파일이 같은 폴더에 있어야 합니다)
print("데이터를 불러오는 중...")
try:
    df_mdd = pd.read_excel("research_data.xlsx", index_col=0, parse_dates=True)
except FileNotFoundError:
    print("❌ 오류: 'research_data.xlsx' 파일을 찾을 수 없습니다. 먼저 데이터를 다운로드하는 코드를 실행해주세요.")
    exit()

# 2. 포트폴리오 수익률 계산
# 가정: 비트코인 100% vs 제안 모델 (STO 90% + BTC 10%)
# 데이터 컬럼명이 정확한지 확인 (BTC-KRW, 329750.KS)
try:
    # 비트코인 일간 변동률
    df_mdd['Bitcoin_Only'] = df_mdd['BTC-KRW'].pct_change()
    
    # 제안 포트폴리오 일간 변동률 (STO: 329750.KS)
    # 329750.KS가 없으면 예외 처리가 필요할 수 있으나, 앞서 만들었다고 가정
    df_mdd['My_Portfolio'] = (df_mdd['BTC-KRW'].pct_change() * 0.1) + (df_mdd['329750.KS'].pct_change() * 0.9)
    
    # NaN(빈 값) 제거 (첫 날은 변동률 계산 불가하므로)
    df_mdd.dropna(inplace=True)

    # 3. 누적 수익지수(Wealth Index) 생성 (1원으로 시작했을 때 자산 변화)
    wealth = (1 + df_mdd[['Bitcoin_Only', 'My_Portfolio']]).cumprod()

    # 4. MDD (Maximum Drawdown) 계산 함수
    def calculate_mdd(series):
        # 지금까지의 최고점(Peak)
        peak = series.expanding(min_periods=1).max()
        # 최고점 대비 현재 하락폭
        drawdown = (series - peak) / peak
        return drawdown

    mdd = wealth.apply(calculate_mdd)

    # 5. 시각화
    plt.figure(figsize=(12, 6))
    
    # 비트코인 MDD 그래프
    plt.plot(mdd.index, mdd['Bitcoin_Only'], label='Bitcoin Only (Max Loss: {:.1%})'.format(mdd['Bitcoin_Only'].min()), color='gray', alpha=0.5)
    
    # 제안 모델 MDD 그래프
    plt.plot(mdd.index, mdd['My_Portfolio'], label='Proposal Model (Max Loss: {:.1%})'.format(mdd['My_Portfolio'].min()), color='blue', linewidth=2)

    # 그래프 채우기 (시각적 효과)
    plt.fill_between(mdd.index, mdd['Bitcoin_Only'], 0, color='gray', alpha=0.1)
    plt.fill_between(mdd.index, mdd['My_Portfolio'], 0, color='blue', alpha=0.1)

    plt.title("Stress Test: Maximum Drawdown Comparison")
    plt.ylabel("Drawdown (%)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # 파일 저장
    plt.savefig('mdd_stress_test.png')
    print("✅ 성공! MDD 분석 그래프가 'mdd_stress_test.png'로 저장되었습니다.")

except KeyError as e:
    print(f"❌ 오류: 엑셀 파일에 필요한 데이터 컬럼이 없습니다. ({e})")
    print("research_data.xlsx 파일을 열어 컬럼명(BTC-KRW, 329750.KS)이 정확한지 확인해주세요.")

    print("비트코인 최대낙폭:", mdd['Bitcoin_Only'].min())
print("내 모델 최대낙폭:", mdd['My_Portfolio'].min())