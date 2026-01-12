

import FinanceDataReader as fdr
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# (선택) 한글 폰트 설정 (Windows: Malgun Gothic, Mac: AppleGothic)
# 코랩에서는 별도 설정이 필요할 수 있으니, 여기서는 영문으로 표기합니다.
plt.rcParams['font.family'] = 'Malgun Gothic' 
plt.rcParams['axes.unicode_minus'] = False

# ==========================================
# 1. 데이터 가져오기
# ==========================================
# KOSPI 200 지수 (심볼: KS200)
# 위클리 옵션이 활발해진 최근 3년 데이터 (2022년 ~ 현재)
print("데이터를 다운로드 중입니다...")
df = fdr.DataReader('KS200', '2022-01-01')

# ==========================================
# 2. 데이터 가공 (변동성 계산)
# ==========================================
# 장중 변동성(Intraday Volatility) = (고가 - 저가) / 시가 * 100
# 즉, 하루 동안 지수가 위아래로 얼마나 흔들렸는지를 %로 계산
df['Volatility'] = (df['High'] - df['Low']) / df['Open'] * 100

# 요일 정보 추가 (0:월, 1:화, 2:수, 3:목, 4:금)
df['DayOfWeek'] = df.index.dayofweek
day_map = {0: 'Mon(We)', 1: 'Tue', 2: 'Wed', 3: 'Thu(We)', 4: 'Fri'}
df['DayName'] = df['DayOfWeek'].map(day_map)

# ==========================================
# 3. 요일별 변동성 평균 계산 및 시각화
# ==========================================
# 요일별로 그룹화하여 평균 변동성 계산
vol_by_day = df.groupby('DayOfWeek')['Volatility'].mean()

print("\n[요일별 평균 장중 변동성 (%)]")
for day, val in zip(day_map.values(), vol_by_day):
    print(f"{day}: {val:.4f}%")

# 그래프 그리기
plt.figure(figsize=(10, 6))
colors = ['red', 'gray', 'gray', 'red', 'gray'] # 월, 목 강조
bars = sns.barplot(x=day_map.values(), y=vol_by_day.values, palette=colors)

plt.title('KOSPI 200 Intraday Volatility by Day (2022~Now)', fontsize=15)
plt.ylabel('Average Volatility (%)')
plt.xlabel('Day of Week (Red: Weekly Option Expiry)')
plt.grid(axis='y', linestyle='--', alpha=0.7)

# 막대 위에 수치 표시
for p in bars.patches:
    bars.annotate(f'{p.get_height():.2f}%', 
                   (p.get_x() + p.get_width() / 2., p.get_height()), 
                   ha = 'center', va = 'center', 
                   xytext = (0, 9), 
                   textcoords = 'offset points')

plt.show()