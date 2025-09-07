# Sentence Rewriting Methods

This folder provides implementations of different sentence rewriting strategies used in our paper.

## 1. Sentence Rewriting using LLMs

We provide two implementations:

- **OpenAI API**
  Script: `rewrite_using_openai.py`
  Usage:
  ```bash
  python rewrite_using_openai.py \
    --news_path data/news.tsv \
    --write_path results/xxx \
    --model_name "gpt-3.5-turbo"

  or
  
  python rewrite_using_openai.py \
    --news_path data/news.tsv \
    --write_path results/xxx \
    --model_name "gpt-4-1106-preview"
  
- **LLama with huggingface**
  Script: `rewrite_using_llama.py`
  Usage:
  ```bash
  python rewrite_using_llama.py \
    --news_path data/news.tsv \
    --write_path results/xxx \
    --model_name "meta-llama/Llama-3.3-70B-Instruct"
  
## 2.Sentence Rewriting using Word Replacement

For dictionary-based word replacement (PMI-based biased/unbiased word lists),  
please refer to below repository:

👉 [MediaBiasinNews](https://github.com/ruanqin0706/MediaBiasinNews)
