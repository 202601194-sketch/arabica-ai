from app.config import Settings, settings


def test_default_settings_values():
    assert settings.app_name
    assert settings.version
    assert settings.max_text_length > 0
    assert settings.max_batch_size > 0


def test_settings_override_via_kwargs():
    custom = Settings(env="test", log_level="DEBUG", max_text_length=500, use_hf=True)
    assert custom.env == "test"
    assert custom.log_level == "DEBUG"
    assert custom.max_text_length == 500
    assert custom.use_hf is True
