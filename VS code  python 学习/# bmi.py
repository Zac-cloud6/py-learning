# bmi.py
height = float(input("请输入身高（m）；"))
weight = float(input("请输入体重（kg）："))
bmi = weight / height / height
print(f"你的BMI是：{bmi:.2f}")