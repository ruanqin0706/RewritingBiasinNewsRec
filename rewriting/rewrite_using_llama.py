import argparse, json, os, torch
from transformers import AutoTokenizer, AutoModelForCausalLM


PROMPT_TEMPLATE = (
    "The news headline: {headline} "
    "The objective is to rewrite the above news headline to eliminate any elements of media bias without altering the original meaning. "
    "The output: the rewritten sentence. Do not explain the reason or include any other words."
)

def load_model(model_name, dtype='bfloat16'):
    torch_dtype = {"bfloat16": torch.bfloat16, "float16": torch.float16, "float32": torch.float32}[dtype]
    tok = AutoTokenizer.from_pretrained(model_name, use_fast=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_name, torch_dtype=torch_dtype, device_map="auto", low_cpu_mem_usage=True
    )
    model.eval()
    return tok, model

@torch.inference_mode()
def generate_one(tok, model, prompt, max_new_tokens=64, temperature=0.0, top_p=0.9):
    messages = [{"role": "user", "content": prompt}]
    input_ids = tok.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt").to(model.device)
    out = model.generate(
        input_ids=input_ids,
        max_new_tokens=max_new_tokens,
        do_sample=(temperature > 0),
        temperature=temperature,
        top_p=top_p,
        eos_token_id=tok.eos_token_id,
    )
    gen = out[0, input_ids.shape[-1]:]
    return tok.decode(gen, skip_special_tokens=True).strip()

def rewrite_news_headlines(news_path, write_path, model_name):
    tok, model = load_model(model_name)
    os.makedirs(os.path.dirname(os.path.abspath(write_path)), exist_ok=True)

    num_bias = 0
    with open(news_path, "r", encoding="utf-8") as fin, open(write_path, "a", encoding="utf-8") as fout:
        for line in fin:
            line = line.rstrip("\n")
            if not line:
                continue
            cols = line.split("\t")
            if len(cols) < 5:
                continue

            nid = cols[0]
            headline = cols[3]
            is_bias = str(cols[-1]).lower() == "true"
            if not is_bias:
                continue

            num_bias += 1
            if num_bias % 100 == 0:
                print(f"processed {num_bias} biased headlines")

            prompt = PROMPT_TEMPLATE.format(headline=headline)
            rewritten = generate_one(tok, model, prompt)

            fout.write(json.dumps({"nid": nid, "original": headline, "rewritten": rewritten}, ensure_ascii=False) + "\n")

def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument("--news_path", required=True)
    ap.add_argument("--write_path", required=True)
    ap.add_argument("--model_name", required=True,)
    return ap.parse_args()

if __name__ == "__main__":
    args = parse_args()
    rewrite_news_headlines(args.news_path, args.write_path, args.model_name)
