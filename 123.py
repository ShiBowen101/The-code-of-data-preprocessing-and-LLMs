from datasets import load_dataset
import datasets as d
from transformers import AutoTokenizer, AutoModelForMaskedLM
from transformers import BertConfig, BertForSequenceClassification
from transformers import TrainingArguments, Trainer, DataCollatorWithPadding
import pandas as pd
import torch
from torch.utils.data import Dataset

# 加载模型
model_path = "bert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForMaskedLM.from_pretrained(model_path)


# 加载数据集
# ds_train = pd.read_parquet('train.parquet')
# ds_test = pd.read_parquet('test.parquet')


# 过滤数据（经过验证此数据不需要）
# ds_train=ds_train.dropna()
# ds_test= ds_test.dropna()
# print(ds_train.shape)
# 创建dataset


class TrainDataset(Dataset):

    def __init__(self) -> None:
        super().__init__()
        self.data = pd.read_parquet('train.parquet')

    def __getitem__(self, index):
        return self.data.iloc[index]["text"], self.data.iloc[index]["label"]

    def __len__(self):
        return len(self.data)


class TestDataset(Dataset):

    def __init__(self) -> None:
        super().__init__()
        self.data = pd.read_parquet('test.parquet')

    def __getitem__(self, index):
        return self.data.iloc[index]["text"], self.data.iloc[index]["label"]

    def __len__(self):
        return len(self.data)


ds_train = TrainDataset()
ds_test = TestDataset()
print(ds_test[0:5])


