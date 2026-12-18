import pandas as pd

try:
    # 嘗試執行某程式
    data = pd.read_csv('CatInfo.csv')
except FileNotFoundError:
    # 發生錯誤時執行(找不到資料集)
    print('找不到資料集')   # 輸出找不到資料集
except pd.errors.EmptyDataError:
    # 發生錯誤時執行(資料集是空檔時)
    print('資料集為空')     # 輸出資料集為空
else:
    # 沒有發生錯誤時執行
    print(data.head())