# word_count.py
filename = input("请输入文件名:")
try:
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        num_lines = len(lines)
        num_words = 0
        for line in lines:
            words = line.split()
            num_words += len(words)
    print(f"行数:{num_lines},单词数: {num_words}")
except FileNotFoundError:
    print("文件不存在")
    