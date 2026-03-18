import argostranslate.package
import argostranslate.translate

_installed = False

def _ensure_language_pair(source: str, target: str):
    """Download language package on first use (cached after that)."""
    global _installed
    if _installed:
        return
    try:
        argostranslate.package.update_package_index()
        available = argostranslate.package.get_available_packages()
        pkg = next(
            (p for p in available if p.from_code == source and p.to_code == target),
            None
        )
        if pkg:
            argostranslate.package.install_from_path(pkg.download())
            _installed = True
            print(f"✅ Argos Translate: {source} → {target} installed")
        else:
            print(f"⚠️  Argos Translate: no package for {source}→{target}")
    except Exception as e:
        print(f"⚠️  Argos Translate setup failed: {e}")

async def translate_text(text: str, target_language: str = "es") -> str:
    """Translate text fully offline using Argos Translate."""
    try:
        _ensure_language_pair("en", target_language)
        return argostranslate.translate.translate(text, "en", target_language)
    except Exception as e:
        print(f"⚠️  Translation failed: {e} — returning original")
        return text
