from zhipuai import ZhipuAI
import pandas as pd
# 上传文件

client = ZhipuAI(api_key="ad7659b2733636d3c5d338801d94601d.MDq36QCvkfEYsPGl")  # 填写您自己的APIKey
result = client.files.create(
    file=open("data_batch.jsonl", "rb"),
    purpose="batch"
)
# 数据提取
data = pd.read_csv("train.csv")
data_api = []
answers = []
labels = []
create = client.batches.create(
    input_file_id=result.id,
    endpoint="/v4/chat/completions",
    auto_delete_input_file=True,
    metadata={
        "description": "Emotion classification"
    }
)
while True:
    print(create)
    # batch_job = client.batches.retrieve(result.id)
    # print(batch_job)
print(create.output_file_id)
# client.files.content返回 _legacy_response.HttpxBinaryResponseContent实例
# content = client.files.content(create.output_file_id)
# print(content)
# content = client.files.content()

# #  结果评估
# accuracy = 0.0
# count = 0
# for i in range(len(answers)):
#     if answers[i] == labels[i]:
#         count = count + 1
# accuracy = count / len(answers)
# df = pd.DataFrame({'answer': answers})
# # df.to_csv("zero-shot-answers.csv")
# print(answers)
# print(labels)
# print(accuracy)
