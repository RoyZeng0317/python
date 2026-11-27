# 檔案路徑庫
from pathlib import Path
# 指定開啟 note.txt 檔案
fp = open("note.txt", "w")
# 根據此 .py 檔案所在資料夾進行與該資料夾有關的 note.txt -> basic/note.txt
# file_path = Path(__file__).parent / "note.txt"
# 檔案路徑(相對路徑)
for i in range(1, 101):
    fp.write(f"{i:03d}. 薯先森是我的男朋友\n")
print("已經將內容寫入檔案內")

if fp != None:
    print("檔案開啟成功!")
else:
    print("檔案開啟失敗")
fp.close()
