from __future__ import annotations

import re
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


class LLM:
    def __init__(self, model_name: str = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=True)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            dtype=torch.float32,
            device_map=None,
        )
        self.model.eval()

    def _shorten(self, text: str) -> str:
        text = (text or "").strip()
        text = re.sub(r"\s+", " ", text)
        parts = re.split(r"(?<=[.!?])\s+", text)
        return " ".join(parts[:2]).strip()

    def generate(self, user_text: str) -> str:
        user_text = (user_text or "").strip()
        if not user_text:
            return "I didn't catch that. Please say it again."

        messages = [
            {"role": "system", "content": "You are a helpful voice assistant. Reply in 1-2 short sentences."},
            {"role": "user", "content": user_text},
        ]

        prompt = self.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        inputs = self.tokenizer(prompt, return_tensors="pt")
        input_len = inputs["input_ids"].shape[1]

        with torch.no_grad():
            out_ids = self.model.generate(
                **inputs,
                max_new_tokens=80,
                do_sample=True,
                temperature=0.7,
                top_p=0.9,
                pad_token_id=self.tokenizer.eos_token_id,
                eos_token_id=self.tokenizer.eos_token_id,
            )

        new_tokens = out_ids[0][input_len:]
        reply = self.tokenizer.decode(new_tokens, skip_special_tokens=True).strip()
        return self._shorten(reply)


_llm_singleton: LLM | None = None


def generate_reply(user_text: str, model_name: str = "TinyLlama/TinyLlama-1.1B-Chat-v1.0") -> str:
    global _llm_singleton
    if _llm_singleton is None:
        _llm_singleton = LLM(model_name=model_name)
    return _llm_singleton.generate(user_text)
