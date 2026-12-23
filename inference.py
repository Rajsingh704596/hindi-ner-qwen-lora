
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
import json

BASE_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"
ADAPTER_PATH = "./final_adapter"

SYSTEM_PROMPT = 'You are a Hindi Named Entity Recognition system.\n\nIdentify these entity types:\nPER = Person\nORG = Organization\nLOC = Location\n\nReturn only valid JSON in this format:\n{\n  "entities": [\n    {"text": "entity name", "type": "PER"}\n  ]\n}\n\nDo not include any explanation.\n'

tokenizer = AutoTokenizer.from_pretrained(ADAPTER_PATH)

base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    dtype=torch.float16,
    device_map="auto"
)

model = PeftModel.from_pretrained(base_model, ADAPTER_PATH)
model.eval()

def predict_ner(sentence):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": sentence}
    ]

    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=150,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    generated = outputs[0][inputs["input_ids"].shape[1]:]
    response = tokenizer.decode(generated, skip_special_tokens=True)

    return json.loads(response)


if __name__ == "__main__":
    sentence = "नरेंद्र मोदी भारत के प्रधानमंत्री हैं।"
    result = predict_ner(sentence)
    print(json.dumps(result, ensure_ascii=False, indent=2))
