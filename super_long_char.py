# ベースとなる絵文字 (4バイト)
base_char = "🧔" 

# 結合用記号 (UTF-8で1つあたり2バイト) 
# U+0300 (Combining Grave Accent) を使用
combining_mark = "\u0300"

# 例えば70 bytes以上の文字がほしかったら、
# (70 - 4 (ベース)) / 2 (結合記号1つ分) = 33個
super_long_char = base_char + (combining_mark * 33)

# 結果の表示
print(f"表示: {super_long_char}")
print(f"UTF-8バイト数: {len(super_long_char.encode('utf-8'))} bytes")
print(f"Python上の文字数（len）: {len(super_long_char)}") 

# ファイルに保存してバイナリエディタ等で確認する場合
with open("long_char.txt", "w", encoding="utf-8") as f:
    f.write(super_long_char)
