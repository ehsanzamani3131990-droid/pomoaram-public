import json
import re
from pathlib import Path

base = Path(__file__).parent
manifest_path = base / "manifest.json"
data = json.loads(manifest_path.read_text(encoding="utf-8"))

required_top = [
    "schemaVersion",
    "latestVersionCode",
    "latestVersionName",
    "themes",
    "quotes",
    "quotesEn",
    "storeUrls",
    "featureFlags",
    "guideTips",
    "remoteChallenges",
]
for key in required_top:
    assert key in data, f"Missing top-level key: {key}"

hex_re = re.compile(r"^#[0-9A-Fa-f]{6}$")
for theme in data["themes"]:
    for c in ["backgroundHex", "surfaceHex", "primaryHex", "secondaryHex", "onSurfaceHex"]:
        assert hex_re.match(theme[c]), f"Invalid color {theme[c]} in theme {theme['id']}"

assert len(data["quotes"]) >= 3, "At least 3 Persian quotes required"
assert len(data["quotesEn"]) >= 3, "At least 3 English quotes required"

# Validate sponsor-ads.json (Direct-sold live sponsor banners)
sponsor_path = base / "sponsor-ads.json"
if sponsor_path.exists():
    sdata = json.loads(sponsor_path.read_text(encoding="utf-8"))
    assert "campaigns" in sdata and isinstance(sdata["campaigns"], list), "sponsor-ads.json missing campaigns list"
    for camp in sdata["campaigns"]:
        for url_field in ("targetUrl", "imageUrl"):
            val = (camp.get(url_field) or "").strip()
            if val:
                assert val.startswith("https://"), f"Security error: {url_field} must use https:// in campaign {camp.get('id')}"
        accent = (camp.get("accentHex") or "#F5C542").strip()
        assert hex_re.match(accent), f"Invalid accentHex {accent} in campaign {camp.get('id')}"

print(
    f"Manifest v{data['schemaVersion']} + SponsorAds OK! "
    f"{len(data['themes'])} themes, {len(data['remoteChallenges'])} challenges, "
    f"{len(data['guideTips'])} guide tips."
)
