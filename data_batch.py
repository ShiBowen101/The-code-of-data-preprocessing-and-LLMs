import json
import pandas as pd

data_api = []
data = pd.read_csv("train.csv")
for i in range(10):
    data_api.append(data["text"][i])
data_batch = []
# 1. 创建需要写入的字典数据
for i in range(len(data_api)):
    data_single = {
        "custom_id": f"request-{str(i + 1)}",  # 每个请求必须包含custom_id且是唯一的，用来将结果和输入进行匹配
        "method": "POST",
        "url": "/v4/chat/completions",
        "body": {
            "model": "glm-4-flash",  # 每个batch文件只能包含对单个模型的请求,支持 glm-4-0520 glm-4-air、glm-4-flash、glm-4、glm-3-turbo.
            "messages": [
                {"role": "system",
                 "content": "Your are an emotion classifier.Users will give you English sentences and you "
                            "will judge the emotion the sentences express,0 stands for good,1 stands for bad."
                            "You only need to response 1 or 0."},
                {"role": "user",
                 "content": data_api[i]

                 },
            ],
            "temperature": 0.1
        }
    }
    data_batch.append(data_single)
# 2. 将数据保存到格式化的 JSON 文件，每组数据占一行

with open('data_batch.jsonl', 'w') as json_file:
    for item in data_batch:
        json_line = json.dumps(item, separators=(',', ': '))
        json_file.write(json_line + '\n')

print("每个字典已按一行保存到JSON文件中！")

