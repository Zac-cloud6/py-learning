# weather.py
import sys
sys.path.append(r'd:\lib\site-packages')  # 强行把 requests 所在的文件夹加入搜索路径

import requests

city = input("请输入城市名（拼音，如 beijing）: ")
url = f"https://wttr.in/{city}?format=%C+%t"

try:
    response = requests.get(url, timeout=5)
    response.encoding = "utf-8"
    print(f"{city} 的天气: {response.text}")
except Exception as e:
    print("请求失败，请检查网络或城市名是否正确")