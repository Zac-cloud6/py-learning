# csv_stats.py
import csv

# 1. 定义读取文件的函数
def read_csv(filename):
    data = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)  # 获取第一行表头（姓名，语文，数学...）
            for row in reader:
                data.append(row)
        return header, data
    except FileNotFoundError:
        print("错误：文件不存在，请检查文件名！")
        return None, None

# 2. 定义计算平均分的函数（跳过第一列姓名，只算数字）
def calculate_averages(data):
    if not data:
        return []
    # 科目数量 = 总列数 - 1（减去"姓名"列）
    num_subjects = len(data[0]) - 1
    sums = [0] * num_subjects
    count = len(data)
    
    for row in data:
        for i in range(num_subjects):
            # 将字符串转为浮点数累加
            sums[i] += float(row[i + 1])
    
    # 计算平均值，保留两位小数
    averages = [round(s / count, 1) for s in sums]
    return averages

# 3. 定义保存结果的函数
def save_result(subjects, averages, output_file="result.txt"):
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("========= 各科平均分统计 =========\n")
        for i, subject in enumerate(subjects):
            f.write(f"{subject}: {averages[i]} 分\n")
        f.write("==================================\n")
    print(f"计算完成！结果已保存到 {output_file}")

# 4. 主程序入口（运行时从这里开始执行）
if __name__ == "__main__":
    filename = input("请输入CSV文件名（例如 scores.csv）: ")
    header, data = read_csv(filename)
    print(f"共统计了 {len(data)} 名学生的成绩")
    
    if header and data:
        # 打印学生人数
        print(f"共统计了 {len(data)} 名学生的成绩")
        
        # 【新增以下这几行代码，用于计算并打印总分】
        print("各学生总分如下：")
        for row in data:
            total = int(row[1]) + int(row[2]) + int(row[3])
            print(f"{row[0]} 的总分是：{total}")
        
        # 获取科目名称（去掉第一列的"姓名"）
        # ... 后面的代码保持不变
        # 获取科目名称（去掉第一列的"姓名"）
        subjects = header[1:]
        # 计算平均分
        avgs = calculate_averages(data)
        # 保存结果
        save_result(subjects, avgs)

    input("按回车键退出...")  # 防止窗口闪退