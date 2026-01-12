import yfinance as yf
import pandas as pd

# 1. 티커 리스트 정의
tickers = ['BTC-KRW', 'ETH-KRW', '329750.KS', '^KS11']

print("데이터 다운로드를 시작합니다... (잠시만 기다려주세요)")

# 2. 데이터 다운로드 (에러 방지를 위해 ['Adj Close']를 바로 붙이지 않음)
# group_by='ticker' 옵션은 나중에 데이터 처리를 쉽게 해줍니다.
# auto_adjust=False로 설정하여 'Adj Close'가 확실히 포함되게 합니다.
raw_data = yf.download(tickers, start="2021-01-01", end="2025-12-31", auto_adjust=False)

# 3. 데이터가 비어있는지 확인 (디버깅)
if raw_data.empty:
    print("❌ 오류: 데이터를 전혀 받아오지 못했습니다. 인터넷 연결이나 티커명을 확인해주세요.")
else:
    print(f"✅ 데이터 다운로드 성공! (데이터 크기: {raw_data.shape})")
    
    # 컬럼 구조 확인을 위해 출력 (문제가 계속되면 이 내용을 알려주세요)
    print("\n[현재 컬럼 목록]")
    print(raw_data.columns)

    try:
        # 'Adj Close' 컬럼만 추출 시도
        # yfinance 버전에 따라 컬럼 레벨이 다를 수 있어 안전하게 처리
        if 'Adj Close' in raw_data.columns:
            final_data = raw_data['Adj Close']
        elif 'Close' in raw_data.columns:
            print("⚠ 'Adj Close'가 없어 'Close' 데이터를 대신 사용합니다.")
            final_data = raw_data['Close']
        else:
            # 멀티인덱스 레벨 문제일 경우 전체 데이터를 엑셀로 저장
            print("⚠ 특정 컬럼 추출에 실패하여 전체 데이터를 저장합니다.")
            final_data = raw_data

        # 4. 엑셀 저장
        final_data.to_excel("research_data.xlsx")
        print("\n🎉 성공! 'research_data.xlsx' 파일이 생성되었습니다.")
        
    except Exception as e:
        print(f"\n❌ 데이터 처리 중 오류 발생: {e}")
        # 비상시 원본 데이터라도 저장
        raw_data.to_excel("research_data_raw.xlsx")
        print("원본 데이터를 'research_data_raw.xlsx'로 저장했습니다.")