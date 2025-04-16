from langdetect import detect_langs

def detect_language(text):
    try:
        if not text.strip() or len(text) < 5:
            return [("Hindi", 1.0, "हिन्दी")]
        lang_detections = detect_langs(text)
        native_lang_map = {
            "en": ("English", "English"), "fr": ("Français", "French"), "es": ("Español", "Spanish"),
            "de": ("Deutsch", "German"), "hi": ("हिन्दी", "Hindi"), "zh": ("中文", "Chinese"),
            "ar": ("العربية", "Arabic"), "ru": ("Русский", "Russian"), "ja": ("日本語", "Japanese")
        }
        detected_options = [(native_lang_map.get(lang.lang, ("Hindi", "हिन्दी"))[1], lang.prob, native_lang_map.get(lang.lang, ("Hindi", "हिन्दी"))[0]) for lang in lang_detections if lang.prob >= 0.3]
        return detected_options[:1] if detected_options else [("Hindi", 0.5, "हिन्दी")]
    except Exception:
        return [("Hindi", 0.5, "हिन्दी")]