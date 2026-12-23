import json
import random
from datetime import datetime, timezone, timedelta

STATUS_LIST = [
    "正在窩裡睡成一顆大福，預計半夜準時開啟滾輪馬拉松。",
    "剛剛把整盆燕麥片塞進頰囊，現在臉頰腫得像兩顆湯圓。",
    "今天心情超好，站在角落伸長脖子偷看主人在幹嘛。",
    "午覺睡到四腳朝天，鬍鬚還在微微抽動，應該夢到吃瓜子了。",
    "正在認真整理臉上的毛毛，努力維持倉鼠界顏值擔當。"
]

SNACK_LIST = [
    "剝好的原味葵花子 3 顆",
    "乾燥紅蘿蔔丁 2 小塊",
    "無調味核桃碎一小角",
    "原味燕麥片 1 小撮",
    "蘋果乾薄片 1 小片"
]

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

tw_time = datetime.now(timezone(timedelta(hours=8)))
data["today_status"] = random.choice(STATUS_LIST)
data["today_snack"] = random.choice(SNACK_LIST)
data["last_updated"] = tw_time.strftime("%Y-%m-%d %H:%M:%S (台灣時間)")

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
