# Load model directly
from transformers import AutoTokenizer, AutoModelForCausalLM

tokenizer = AutoTokenizer.from_pretrained(pretrained_model_name_or_path="llama3-8b-derta")
model = AutoModelForCausalLM.from_pretrained(pretrained_model_name_or_path="llama3-8b-derta")
