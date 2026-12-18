# 假設資料集為:
students = ["bob", "daniel", "joy", "zie", "he", "Q"]
score = ['12', '95', '100', '85', '95', None]

for i in students:  # 每個人都需要執行一遍查看結果
    for j in score:
        try:
            # 嘗試知道學生成績
            print(float(j))
        except(ValueError, TypeError):  # 如果值並非浮點數函數或正整數或類型錯誤
            print(f'無效資料:{j}')