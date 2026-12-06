import os
import subprocess
import tempfile
from build_images import get_theme_wrapper, get_exp10_db_content

v = "version-5-creative-technical"
out_path = os.path.abspath(os.path.join("output", v, "images", "exp10_db_output.png"))
inner_html = get_exp10_db_content(v)
full_html = get_theme_wrapper(v, "Experiment 10 - Database User Registration", "browser", inner_html)

with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
    f.write(full_html)
    tmp = f.name

cmd = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--window-size=950,700",
    f"--screenshot={out_path}",
    f"file:///{tmp.replace(os.sep, '/')}"
]
res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
if os.path.exists(tmp):
    os.remove(tmp)
print("exp10_db_output.png exists:", os.path.exists(out_path))
