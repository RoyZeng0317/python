age = int(input("請輸入您的年齡: "))

if age < 0:
    raise ValueError("年齡不能小於 0")
else:
    print("已經紀錄下您的年齡")

