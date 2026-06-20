"""
Translation service. Default model is AI4Bharat IndicTrans2, which has
verified support for English -> Malayalam (unlike MarianMT, which does not
reliably cover this language pair).

Owned by: Person A (AI pipeline)

NOTE: This is a stub. IndicTrans2 requires a specific preprocessing/
postprocessing pipeline (IndicProcessor) — fill in real logic before relying
on this for the demo. See: https://github.com/AI4Bharat/IndicTrans2
"""
from app.models.schemas import TranslationResult


def translate_text(text: str, source_lang: str, target_lang: str) -> TranslationResult:
    """
    Translate `text` from `source_lang` to `target_lang`.

    Args:
        text: resolved English sentence, e.g. "put the bottle on the table"
        source_lang: e.g. "eng_Latn"
        target_lang: e.g. "mal_Mlym"

    Returns:
        TranslationResult with the translated text.
    """
    # TODO: replace with real IndicTrans2 inference call.
    raise NotImplementedError("translate_text is a stub — implement model inference here")
