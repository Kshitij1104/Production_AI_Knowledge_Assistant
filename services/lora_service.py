"""
EXPERIMENTAL LoRA MODEL SERVICE

This model is NOT used as the primary production
answering model.

Evaluation showed that the fine-tuned model does
not reliably handle project-specific knowledge,
tool routing, calculations, SQL, or unknown-answer
behavior.

Production requests continue to use:

    LangGraph
        ↓
    Router
        ↓
    RAG / MCP
        ↓
    Final Answer

This service exists for experimentation and
future model-improvement work.
"""

"""
LoRA model service.

Loads the base language model together with the
fine-tuned LoRA adapter.
"""

import torch

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
)

from peft import PeftModel

from fine_tuning.config import (
    BASE_MODEL,
    OUTPUT_DIR,
)


class LoRAService:

    def __init__(self):

        self.device = (
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

        print(
            f"Loading LoRA model on {self.device}..."
        )

        # ----------------------------------------------------
        # Tokenizer
        # ----------------------------------------------------

        self.tokenizer = (
            AutoTokenizer.from_pretrained(
                BASE_MODEL
            )
        )

        if self.tokenizer.pad_token is None:

            self.tokenizer.pad_token = (
                self.tokenizer.eos_token
            )

        # ----------------------------------------------------
        # Base model
        # ----------------------------------------------------

        base_model = (
            AutoModelForCausalLM.from_pretrained(
                BASE_MODEL
            )
        )

        # ----------------------------------------------------
        # LoRA adapter
        # ----------------------------------------------------

        self.model = PeftModel.from_pretrained(
            base_model,
            OUTPUT_DIR
        )

        self.model.to(
            self.device
        )

        self.model.eval()

        print(
            "✅ LoRA model loaded"
        )

    # ========================================================
    # GENERATE
    # ========================================================

    def generate(
        self,
        prompt: str,
        max_new_tokens: int = 100
    ):

        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ]

        # Use the model's chat template when available
        if hasattr(
            self.tokenizer,
            "apply_chat_template"
        ):

            formatted_prompt = (
                self.tokenizer.apply_chat_template(
                    messages,
                    tokenize=False,
                    add_generation_prompt=True
                )
            )

        else:

            formatted_prompt = prompt

        inputs = self.tokenizer(
            formatted_prompt,
            return_tensors="pt"
        )

        inputs = {
            key: value.to(self.device)
            for key, value in inputs.items()
        }

        with torch.no_grad():

            outputs = self.model.generate(
                **inputs,
                max_new_tokens=max_new_tokens,
                do_sample=False,
                pad_token_id=(
                    self.tokenizer.pad_token_id
                )
            )

        generated_tokens = outputs[
            0
        ][
            inputs["input_ids"].shape[1]:
        ]

        response = self.tokenizer.decode(
            generated_tokens,
            skip_special_tokens=True
        )

        return response.strip()