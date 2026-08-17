"""
Model strategy layer.

Controls which AI model is used by the application.
"""

from config.settings import MODEL_MODE
from llm.factory import create_llm


class ModelStrategy:

    def __init__(self, mode=None):

        self.mode = mode or MODEL_MODE

        self._model = None

        self._validate_mode()

    # ========================================================
    # VALIDATION
    # ========================================================

    def _validate_mode(self):

        valid_modes = {
            "production",
            "lora"
        }

        if self.mode not in valid_modes:

            raise ValueError(
                f"Invalid MODEL_MODE '{self.mode}'. "
                f"Expected one of: {valid_modes}"
            )

    # ========================================================
    # MODEL
    # ========================================================

    @property
    def model(self):

        if self._model is None:

            if self.mode == "production":

                self._model = create_llm()

            elif self.mode == "lora":

                from services.lora_service import LoRAService

                self._model = LoRAService()

        return self._model

    # ========================================================
    # GENERATE
    # ========================================================

    def generate(self, prompt):

        if self.mode == "production":

            response = self.model.invoke(prompt)

            return response.content

        if self.mode == "lora":

            return self.model.generate(prompt)

        raise ValueError(
            f"Unsupported model mode: {self.mode}"
        )

    # ========================================================
    # MODEL INFORMATION
    # ========================================================

    def get_model_info(self):

        return {
            "mode": self.mode,
            "model": type(self.model).__name__,
            "production": self.mode == "production"
        }