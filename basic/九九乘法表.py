# 僅有將變數 i * i 的乘法表
for c in range(11, 26):
    for r in range(11, 26):
        print(f"{c:02d} x {r:02d} = {c * r:02d}", end="   ")
    print()