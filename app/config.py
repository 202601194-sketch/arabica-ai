import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    env: str = os.getenv("ARABICA_ENV", "development")
    app_name: str = "Arabica AI"
    version: str = "1.9.4"
    max_text_length: int = int(os.getenv("ARABICA_MAX_TEXT_LENGTH", "5000"))
    max_batch_size: int = int(os.getenv("ARABICA_MAX_BATCH_SIZE", "64"))
    use_hf: bool = os.getenv("ARABICA_USE_HF", "0").strip() in {"1", "true", "yes"}
    hf_model_name: str = os.getenv("ARABICA_HF_MODEL", "CAMeL-Lab/bert-base-arabic-camelbert-mix")
    eval_api_key: str = os.getenv("ARABICA_EVAL_API_KEY", "")
    allow_unauth_eval: bool = os.getenv("ARABICA_ALLOW_UNAUTH_EVAL", "0").strip() in {"1", "true", "yes"}
    log_level: str = os.getenv("ARABICA_LOG_LEVEL", "INFO").upper()


settings = Settings()
