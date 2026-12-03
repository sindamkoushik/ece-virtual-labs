import os
import re

html_files = sorted(
    f for f in os.listdir(".")
    if f.endswith(".html") and f.lower() != "index.html"
)

back_button = (
    '\n<a href="index.html" style="position:fixed;bottom:16px;right:16px;'
    'background:#0d6efd;color:#fff;padding:8px 14px;border-radius:6px;'
    'text-decoration:none;font-family:system-ui,sans-serif;font-size:14px;'
    'box-shadow:0 2px 6px rgba(0,0,0,0.2);z-index:9999;">&larr; Home</a>\n'
)

cards = []
for filename in html_files:
    with open(filename, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Extract title from <title> tag or fallback to filename
    match = re.search(r"<title>(.*?)</title>", content, re.IGNORECASE | re.DOTALL)
    title = match.group(1).strip() if match else filename.replace(".html", "").replace("_", " ").replace("-", " ").title()
    cards.append(f'    <a href="{filename}" class="card"><h3>{title}</h3><p>{filename}</p></a>')

    # Inject Back to Home button if not already present
    if 'href="index.html"' not in content:
        if "</body>" in content.lower():
            content = re.sub(r"</body>", back_button + "</body>", content, count=1, flags=re.IGNORECASE)
        else:
            content += back_button
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)

index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ECE Virtual Labs</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 1100px; margin: 40px auto; padding: 0 20px; background: #f8f9fa; color: #212529; }}
    h1 {{ border-bottom: 2px solid #0d6efd; padding-bottom: 10px; }}
    #search {{ width: 100%; padding: 12px; font-size: 16px; margin: 16px 0 24px; border: 1px solid #ced4da; border-radius: 6px; box-sizing: border-box; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px; }}
    .card {{ background: #fff; padding: 18px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.08); text-decoration: none; color: inherit; border: 1px solid transparent; transition: transform 0.15s, border-color 0.15s; }}
    .card:hover {{ border-color: #0d6efd; transform: translateY(-2px); }}
    .card h3 {{ margin: 0 0 8px 0; color: #0d6efd; font-size: 1.05rem; }}
    .card p {{ margin: 0; font-size: 0.8rem; color: #6c757d; word-break: break-all; }}
  </style>
</head>
<body>
  <h1>ECE Virtual Labs ({len(cards)} Simulations)</h1>
  <input type="text" id="search" placeholder="Search simulations..." onkeyup="filterCards()">
  <div class="grid" id="grid">
{chr(10).join(cards)}
  </div>
  <script>
    function filterCards() {{
      const q = document.getElementById('search').value.toLowerCase();
      document.querySelectorAll('.card').forEach(c => {{
        c.style.display = c.innerText.toLowerCase().includes(q) ? '' : 'none';
      }});
    }}
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html)

print(f"Done! Created index.html and updated {len(cards)} simulation files.")
input("Press Enter to close...")
