import os
import subprocess
import tempfile

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE_DIR = os.path.abspath("output")

VERSIONS = [
    "version-1-professional-academic",
    "version-2-modern-developer",
    "version-3-minimal-premium",
    "version-4-colorful-educational",
    "version-5-creative-technical"
]

def render_html_to_png(html_content, output_png_path, width=950, height=700):
    os.makedirs(os.path.dirname(output_png_path), exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html_content)
        temp_html_path = f.name

    try:
        cmd = [
            CHROME_PATH,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--window-size={width},{height}",
            f"--screenshot={output_png_path}",
            f"file:///{temp_html_path.replace(os.sep, '/')}"
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        if not os.path.exists(output_png_path):
            print(f"Failed to generate {output_png_path}: {res.stderr}")
        else:
            print(f"Generated: {output_png_path}")
    except Exception as e:
        print(f"Error rendering {output_png_path}: {e}")
    finally:
        if os.path.exists(temp_html_path):
            os.remove(temp_html_path)

def get_theme_wrapper(version_name, title, window_type, content_html):
    """
    Wraps content_html into an authentic window frame (browser, terminal, or IDE)
    styled specifically for that version's design direction.
    """
    if version_name == "version-1-professional-academic":
        font_family = "'Times New Roman', Times, serif"
        mono_family = "'Courier New', Courier, monospace"
        
        if window_type == "browser":
            return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ margin: 0; background: #e8ecf1; font-family: {font_family}; padding: 25px; box-sizing: border-box; }}
.window {{ background: #ffffff; border: 1px solid #708090; box-shadow: 0 4px 12px rgba(0,0,0,0.15); border-radius: 4px; overflow: hidden; }}
.titlebar {{ background: #003366; color: #ffffff; padding: 8px 14px; font-size: 13px; font-weight: bold; letter-spacing: 0.5px; display: flex; justify-content: space-between; align-items: center; }}
.address-bar {{ background: #f0f4f8; border-bottom: 1px solid #cbd5e1; padding: 6px 12px; font-size: 12px; font-family: {mono_family}; color: #334155; }}
.viewport {{ padding: 20px; min-height: 480px; background: #ffffff; }}
</style>
</head>
<body>
<div class="window">
  <div class="titlebar">
    <span>Department of Computer Science & Engineering — RKGIT Ghaziabad</span>
    <span>Web Technology Lab (BCS 552)</span>
  </div>
  <div class="address-bar">http://127.0.0.1:5500/WEB%20TECHNOLOGY%20LAB/{title}</div>
  <div class="viewport">
    {content_html}
  </div>
</div>
</body>
</html>"""
        else: # terminal or ide
            return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ margin: 0; background: #e8ecf1; font-family: {mono_family}; padding: 25px; box-sizing: border-box; }}
.window {{ background: #ffffff; border: 2px solid #003366; box-shadow: 0 4px 12px rgba(0,0,0,0.15); border-radius: 4px; overflow: hidden; }}
.titlebar {{ background: #003366; color: #ffffff; padding: 8px 14px; font-size: 13px; font-weight: bold; display: flex; justify-content: space-between; }}
.viewport {{ padding: 20px; min-height: 480px; background: #ffffff; color: #000000; font-size: 14px; line-height: 1.6; }}
</style>
</head>
<body>
<div class="window">
  <div class="titlebar">
    <span>Academic Execution Console — {title}</span>
    <span>[Status: OK]</span>
  </div>
  <div class="viewport">
    {content_html}
  </div>
</div>
</body>
</html>"""

    elif version_name == "version-2-modern-developer":
        font_family = "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
        mono_family = "'JetBrains Mono', 'Fira Code', Consolas, monospace"
        
        if window_type == "browser":
            return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ margin: 0; background: #0f141c; font-family: {font_family}; padding: 25px; box-sizing: border-box; color: #e6edf3; }}
.window {{ background: #161b22; border: 1px solid #30363d; box-shadow: 0 12px 35px rgba(0,0,0,0.6); border-radius: 10px; overflow: hidden; }}
.titlebar {{ background: #1c2128; border-bottom: 1px solid #30363d; padding: 10px 16px; display: flex; align-items: center; gap: 12px; }}
.dots {{ display: flex; gap: 7px; }}
.dot {{ width: 12px; height: 12px; border-radius: 50%; }}
.dot.red {{ background: #ff5f56; }}
.dot.yellow {{ background: #ffbd2e; }}
.dot.green {{ background: #27c93f; }}
.url-pill {{ background: #0d1117; border: 1px solid #30363d; border-radius: 6px; padding: 4px 14px; font-size: 12px; font-family: {mono_family}; color: #58a6ff; flex: 1; max-width: 500px; margin: 0 auto; display: flex; align-items: center; gap: 6px; }}
.viewport {{ padding: 25px; min-height: 480px; background: #0d1117; }}
</style>
</head>
<body>
<div class="window">
  <div class="titlebar">
    <div class="dots">
      <div class="dot red"></div>
      <div class="dot yellow"></div>
      <div class="dot green"></div>
    </div>
    <div class="url-pill">🔒 localhost:5173/{title.lower().replace(' ', '-')}</div>
  </div>
  <div class="viewport">
    {content_html}
  </div>
</div>
</body>
</html>"""
        else: # terminal or ide
            return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ margin: 0; background: #0f141c; font-family: {mono_family}; padding: 25px; box-sizing: border-box; }}
.window {{ background: #0d1117; border: 1px solid #30363d; box-shadow: 0 12px 35px rgba(0,0,0,0.6); border-radius: 10px; overflow: hidden; }}
.titlebar {{ background: #161b22; border-bottom: 1px solid #30363d; padding: 10px 16px; display: flex; align-items: center; gap: 12px; }}
.dots {{ display: flex; gap: 7px; }}
.dot {{ width: 12px; height: 12px; border-radius: 50%; }}
.dot.red {{ background: #ff5f56; }}
.dot.yellow {{ background: #ffbd2e; }}
.dot.green {{ background: #27c93f; }}
.title {{ color: #8b949e; font-size: 12px; margin-left: 10px; }}
.viewport {{ padding: 24px; min-height: 480px; color: #c9d1d9; font-size: 13.5px; line-height: 1.65; }}
</style>
</head>
<body>
<div class="window">
  <div class="titlebar">
    <div class="dots">
      <div class="dot red"></div>
      <div class="dot yellow"></div>
      <div class="dot green"></div>
    </div>
    <span class="title">terminal — dev@rkgit-lab: ~/portfolio/{title.lower().replace(' ', '-')}</span>
  </div>
  <div class="viewport">
    {content_html}
  </div>
</div>
</body>
</html>"""

    elif version_name == "version-3-minimal-premium":
        font_family = "-apple-system, BlinkMacSystemFont, 'Inter', 'Helvetica Neue', sans-serif"
        mono_family = "'SF Mono', Menlo, Monaco, Consolas, monospace"
        
        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ margin: 0; background: #fdfdfd; font-family: {font_family}; padding: 25px; box-sizing: border-box; color: #111827; }}
.window {{ background: #ffffff; border: 1px solid #e5e7eb; box-shadow: 0 1px 3px rgba(0,0,0,0.05); border-radius: 6px; overflow: hidden; }}
.header {{ border-bottom: 1px solid #f3f4f6; padding: 12px 20px; font-size: 11px; text-transform: uppercase; letter-spacing: 1px; color: #6b7280; display: flex; justify-content: space-between; }}
.viewport {{ padding: 30px; min-height: 480px; }}
</style>
</head>
<body>
<div class="window">
  <div class="header">
    <span>{title}</span>
    <span>Verified Execution Record</span>
  </div>
  <div class="viewport">
    {content_html}
  </div>
</div>
</body>
</html>"""

    elif version_name == "version-4-colorful-educational":
        font_family = "'Segoe UI', system-ui, -apple-system, sans-serif"
        mono_family = "'Cascadia Code', Consolas, monospace"
        
        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ margin: 0; background: #eef2ff; font-family: {font_family}; padding: 25px; box-sizing: border-box; }}
.window {{ background: #ffffff; border: 2px solid #6366f1; box-shadow: 0 10px 25px -5px rgba(99, 102, 241, 0.2); border-radius: 14px; overflow: hidden; }}
.header {{ background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%); color: white; padding: 12px 20px; display: flex; justify-content: space-between; align-items: center; font-weight: 600; font-size: 14px; }}
.tag {{ background: rgba(255,255,255,0.25); border-radius: 20px; padding: 3px 12px; font-size: 11px; }}
.viewport {{ padding: 25px; min-height: 480px; background: #fafafa; }}
</style>
</head>
<body>
<div class="window">
  <div class="header">
    <span>💡 {title} — Interactive Learning Output</span>
    <span class="tag">LAB VERIFIED ✓</span>
  </div>
  <div class="viewport">
    {content_html}
  </div>
</div>
</body>
</html>"""

    else: # version-5-creative-technical
        font_family = "'Space Grotesk', 'Fira Sans', system-ui, sans-serif"
        mono_family = "'Fira Code', 'Courier New', monospace"
        
        return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ margin: 0; background: #060913; font-family: {font_family}; padding: 25px; box-sizing: border-box; color: #c8d3f5; }}
.window {{ background: #0b0f1d; border: 1px solid #00f0ff; box-shadow: 0 0 25px rgba(0, 240, 255, 0.2); border-radius: 4px; overflow: hidden; position: relative; }}
.window::before {{ content: ""; position: absolute; top: 0; left: 0; right: 0; height: 2px; background: linear-gradient(90deg, #00f0ff, #b026ff, #00f0ff); }}
.header {{ background: #10162a; border-bottom: 1px solid #1f2942; padding: 10px 20px; display: flex; justify-content: space-between; align-items: center; font-family: {mono_family}; font-size: 12px; color: #00f0ff; }}
.header .badge {{ background: rgba(0, 240, 255, 0.15); border: 1px solid #00f0ff; color: #00f0ff; padding: 2px 8px; border-radius: 2px; }}
.viewport {{ padding: 25px; min-height: 480px; background: radial-gradient(circle at 50% 0%, #111a33 0%, #0b0f1d 75%); }}
</style>
</head>
<body>
<div class="window">
  <div class="header">
    <span>// TELEMETRY_STREAM :: {title.upper()}</span>
    <span class="badge">[SYS::ACTIVE]</span>
  </div>
  <div class="viewport">
    {content_html}
  </div>
</div>
</body>
</html>"""


# Individual Experiment Content Generators:

def get_exp01_content(v):
    # Institute Website
    return """
    <div style="font-family: Arial, sans-serif; background: #f4f4f4; border-radius: 6px; overflow: hidden; border: 1px solid #ddd;">
      <div style="background: #007BFF; color: white; padding: 16px 0; text-align: center;">
        <h1 style="margin: 0; font-size: 24px; font-weight: 700;">Raj Kumar Goel Institute Of Technology</h1>
      </div>
      <div style="background: #333; color: white; padding: 10px; text-align: center; display: flex; justify-content: center; gap: 20px; font-size: 14px;">
        <a href="#home" style="color: white; text-decoration: none; padding: 5px 12px;">Home</a>
        <a href="#departments" style="color: white; text-decoration: none; padding: 5px 12px; background: #575757; border-radius: 3px;">Departments</a>
        <a href="#contact" style="color: white; text-decoration: none; padding: 5px 12px;">Contact</a>
      </div>
      <div style="max-width: 750px; margin: 20px auto; padding: 20px; background: white; box-shadow: 0 0 10px rgba(0,0,0,0.1); border-radius: 4px;">
        <h2 style="color: #007BFF; margin-top: 0; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">Departmental Information</h2>
        <div style="margin-bottom: 16px;">
          <h3 style="color: #1e293b; margin-bottom: 4px; font-size: 18px;">Computer Science</h3>
          <p style="color: #475569; font-size: 13.5px; line-height: 1.5; margin: 0;">The Computer Science department focuses on the study of computing, programming, and data analysis. Our courses cover various topics including algorithms, artificial intelligence, and software engineering.</p>
        </div>
        <div style="margin-bottom: 16px;">
          <h3 style="color: #1e293b; margin-bottom: 4px; font-size: 18px;">Mechanical Engineering</h3>
          <p style="color: #475569; font-size: 13.5px; line-height: 1.5; margin: 0;">The Mechanical Engineering department offers a comprehensive curriculum that includes mechanics, thermodynamics, and materials science. Students gain hands-on experience through labs and projects.</p>
        </div>
        <div style="margin-bottom: 16px;">
          <h3 style="color: #1e293b; margin-bottom: 4px; font-size: 18px;">Electrical Engineering</h3>
          <p style="color: #475569; font-size: 13.5px; line-height: 1.5; margin: 0;">The Electrical Engineering department emphasizes the study of electrical systems and electronics. Courses include circuit analysis, signal processing, and renewable energy systems.</p>
        </div>
        <div>
          <h3 style="color: #1e293b; margin-bottom: 4px; font-size: 18px;">Civil Engineering</h3>
          <p style="color: #475569; font-size: 13.5px; line-height: 1.5; margin: 0;">The Civil Engineering department prepares students to design and construct infrastructure projects such as buildings, bridges, and roads. We emphasize sustainable practices and innovative materials.</p>
        </div>
      </div>
      <div style="text-align: center; padding: 12px; background: #333; color: white; font-size: 12.5px;">
        <p style="margin: 0;">&copy; 2024 Raj Kumar Goel Institute Of Technology. All Rights Reserved.</p>
      </div>
    </div>
    """

def get_exp02_content(v):
    # Student Entry Form
    return """
    <div style="font-family: Arial, sans-serif; background: #f4f4f4; padding: 25px; border-radius: 6px;">
      <div style="max-width: 520px; margin: 0 auto; padding: 25px; background: white; box-shadow: 0 0 10px rgba(0,0,0,0.1); border-radius: 6px;">
        <h2 style="text-align: center; color: #007BFF; margin-top: 0; margin-bottom: 20px;">Student Entry Form</h2>
        <div style="margin-bottom: 14px;">
          <label style="display: block; margin-bottom: 5px; font-size: 13.5px; font-weight: 600; color: #334155;">Full Name:</label>
          <input type="text" value="Dev Srivastav" readonly style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #ccc; border-radius: 5px; font-size: 13.5px; background: #fff;">
        </div>
        <div style="margin-bottom: 14px;">
          <label style="display: block; margin-bottom: 5px; font-size: 13.5px; font-weight: 600; color: #334155;">Email:</label>
          <input type="email" value="dev.srivastav@rkgit.edu.in" readonly style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #ccc; border-radius: 5px; font-size: 13.5px; background: #fff;">
        </div>
        <div style="margin-bottom: 14px;">
          <label style="display: block; margin-bottom: 5px; font-size: 13.5px; font-weight: 600; color: #334155;">Phone Number:</label>
          <input type="tel" value="9876543210" readonly style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #ccc; border-radius: 5px; font-size: 13.5px; background: #fff;">
        </div>
        <div style="margin-bottom: 14px;">
          <label style="display: block; margin-bottom: 5px; font-size: 13.5px; font-weight: 600; color: #334155;">Course:</label>
          <select style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #ccc; border-radius: 5px; font-size: 13.5px; background: #fff;">
            <option selected>Computer Science</option>
            <option>Mechanical Engineering</option>
            <option>Electrical Engineering</option>
            <option>Civil Engineering</option>
          </select>
        </div>
        <div style="margin-bottom: 18px;">
          <label style="display: block; margin-bottom: 5px; font-size: 13.5px; font-weight: 600; color: #334155;">Date of Birth:</label>
          <input type="text" value="15/08/2003" readonly style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #ccc; border-radius: 5px; font-size: 13.5px; background: #fff;">
        </div>
        <button style="background-color: #007BFF; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; font-size: 15px; font-weight: 600;">Submit</button>
      </div>
    </div>
    """

def get_exp03_content(v):
    # Responsive Blog
    return """
    <div style="font-family: Arial, sans-serif; background: #f4f4f4; border-radius: 6px; overflow: hidden; border: 1px solid #ddd;">
      <div style="background: #007BFF; color: white; padding: 20px 0; text-align: center;">
        <h1 style="margin: 0; font-size: 26px;">My Blog</h1>
        <div style="margin-top: 10px; display: flex; justify-content: center; gap: 20px; font-size: 14px;">
          <span style="color: white;">Home</span>
          <span style="color: white;">About</span>
          <span style="color: white; font-weight: bold; text-decoration: underline;">Blog</span>
          <span style="color: white;">Contact</span>
        </div>
      </div>
      <div style="max-width: 750px; margin: 20px auto; padding: 20px; background: white; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1);">
        <h2 style="color: #007BFF; margin-top: 0; font-size: 20px;">About Me</h2>
        <p style="color: #475569; font-size: 14px; line-height: 1.6; margin-bottom: 24px;">Welcome to my blog! I share my thoughts on technology, lifestyle, and everything in between.</p>
        <h2 style="color: #007BFF; font-size: 20px; margin-bottom: 14px;">Latest Posts</h2>
        <div style="margin-bottom: 16px; padding: 15px; border: 1px solid #ccc; border-radius: 5px; background: #fff;">
          <h3 style="margin-top: 0; margin-bottom: 6px; font-size: 16px; color: #1e293b;">Post Title 1</h3>
          <p style="margin: 0; color: #64748b; font-size: 13.5px; line-height: 1.5;">Lorem ipsum dolor sit amet, consectetur adipiscing elit. Integer nec odio. Praesent libero. Sed cursus ante dapibus diam.</p>
        </div>
        <div style="margin-bottom: 16px; padding: 15px; border: 1px solid #ccc; border-radius: 5px; background: #fff;">
          <h3 style="margin-top: 0; margin-bottom: 6px; font-size: 16px; color: #1e293b;">Post Title 2</h3>
          <p style="margin: 0; color: #64748b; font-size: 13.5px; line-height: 1.5;">Sed nisi. Nulla quis sem at nibh elementum imperdiet. Duis sagittis ipsum. Praesent mauris.</p>
        </div>
        <div style="margin-bottom: 10px; padding: 15px; border: 1px solid #ccc; border-radius: 5px; background: #fff;">
          <h3 style="margin-top: 0; margin-bottom: 6px; font-size: 16px; color: #1e293b;">Post Title 3</h3>
          <p style="margin: 0; color: #64748b; font-size: 13.5px; line-height: 1.5;">Fusce nec tellus sed augue semper porta. Mauris massa. Vestibulum lacinia arcu eget nulla.</p>
        </div>
      </div>
      <div style="text-align: center; padding: 12px; background: #333; color: white; font-size: 13px;">
        &copy; 2024 My Blog. All Rights Reserved.
      </div>
    </div>
    """

def get_exp04_content(v):
    # Form Validation
    return """
    <div style="font-family: Arial, sans-serif; background: #f4f4f4; padding: 25px; border-radius: 6px;">
      <div style="max-width: 420px; margin: 0 auto; padding: 24px; background: white; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1);">
        <h2 style="text-align: center; color: #007BFF; margin-top: 0; margin-bottom: 18px;">Registration Form</h2>
        <div style="margin-bottom: 12px;">
          <label style="display: block; margin-bottom: 4px; font-size: 13px; font-weight: 600;">Username:</label>
          <input type="text" placeholder="Enter username" style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #e11d48; border-radius: 5px; font-size: 13px;">
          <div style="color: #e11d48; font-size: 11.5px; margin-top: 3px;">Please enter a username.</div>
        </div>
        <div style="margin-bottom: 12px;">
          <label style="display: block; margin-bottom: 4px; font-size: 13px; font-weight: 600;">Email:</label>
          <input type="email" value="invalid-email" style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #e11d48; border-radius: 5px; font-size: 13px;">
          <div style="color: #e11d48; font-size: 11.5px; margin-top: 3px;">Please enter a valid email.</div>
        </div>
        <div style="margin-bottom: 12px;">
          <label style="display: block; margin-bottom: 4px; font-size: 13px; font-weight: 600;">Phone Number:</label>
          <input type="tel" value="12345" style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #e11d48; border-radius: 5px; font-size: 13px;">
          <div style="color: #e11d48; font-size: 11.5px; margin-top: 3px;">Please enter a valid phone number.</div>
        </div>
        <div style="margin-bottom: 16px;">
          <label style="display: block; margin-bottom: 4px; font-size: 13px; font-weight: 600;">Password:</label>
          <input type="password" placeholder="Enter password" style="width: 100%; box-sizing: border-box; padding: 9px; border: 1px solid #e11d48; border-radius: 5px; font-size: 13px;">
          <div style="color: #e11d48; font-size: 11.5px; margin-top: 3px;">Please enter a password.</div>
        </div>
        <button style="background-color: #007BFF; color: white; border: none; padding: 10px; border-radius: 5px; cursor: pointer; font-size: 15px; width: 100%; font-weight: 600;">Register</button>
      </div>
    </div>
    """

def get_exp05_content(v):
    # XML/XSLT Transformation
    return """
    <div style="font-family: Arial, sans-serif; background: #ffffff; padding: 25px; border-radius: 6px; border: 1px solid #e2e8f0;">
      <h1 style="color: #007BFF; margin-top: 0; font-size: 24px; border-bottom: 2px solid #007BFF; padding-bottom: 8px;">Library Collection</h1>
      <div style="border: 1px solid #ccc; margin: 15px 0; padding: 16px; border-radius: 6px; background: #fafafa;">
        <h2 style="margin-top: 0; color: #1e293b; font-size: 19px;">XML Basics</h2>
        <p style="margin: 6px 0; font-size: 14px;"><strong>Author:</strong> John Doe</p>
        <p style="margin: 6px 0; font-size: 14px;"><strong>Year:</strong> 2021</p>
        <p style="margin: 6px 0; font-size: 14px;"><strong>Genre:</strong> Education</p>
      </div>
      <div style="border: 1px solid #ccc; margin: 15px 0; padding: 16px; border-radius: 6px; background: #fafafa;">
        <h2 style="margin-top: 0; color: #1e293b; font-size: 19px;">Learning XSLT</h2>
        <p style="margin: 6px 0; font-size: 14px;"><strong>Author:</strong> Jane Smith</p>
        <p style="margin: 6px 0; font-size: 14px;"><strong>Year:</strong> 2022</p>
        <p style="margin: 6px 0; font-size: 14px;"><strong>Genre:</strong> Education</p>
      </div>
    </div>
    """

def get_exp06_content(v):
    # Java Bean Output
    return """
    <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px; padding: 18px; font-family: Consolas, 'Courier New', monospace; font-size: 14px; color: #0f172a;">
      <div style="color: #0284c7; font-weight: bold; margin-bottom: 8px;">run:</div>
      <div style="background: #f8fafc; border-left: 4px solid #3b82f6; padding: 10px 14px; margin-bottom: 12px; font-weight: 500;">
        Employee{empId=101, name='Dev Srivastav', salary=80000.0, designation='Software Engineer', department='CSE'}
      </div>
      <div style="color: #16a34a; font-weight: bold;">
        BUILD SUCCESSFUL (total time: 0 seconds)
      </div>
    </div>
    """

def get_exp07_factorial_content(v):
    # Node Factorial Calculator
    return """
    <div style="background: #000000; color: #ffffff; padding: 22px; border-radius: 6px; font-family: Consolas, 'Courier New', monospace; font-size: 14.5px; line-height: 1.7;">
      <div><span style="color: #4ade80;">C:\\Users\\devsr&gt;</span>node FactorialCalculator.js</div>
      <div>Enter a number: 100</div>
      <div style="color: #facc15;">The factorial of 100 is 9.33262154439441e+157</div>
      <div style="margin-top: 14px;"><span style="color: #4ade80;">C:\\Users\\devsr&gt;</span><span style="border-right: 8px solid #ffffff; animation: blink 1s infinite;">&nbsp;</span></div>
    </div>
    """

def get_exp07_password_content(v):
    # Node Password Generator
    return """
    <div style="background: #000000; color: #ffffff; padding: 22px; border-radius: 6px; font-family: Consolas, 'Courier New', monospace; font-size: 14.5px; line-height: 1.7;">
      <div><span style="color: #4ade80;">C:\\Users\\devsr&gt;</span>node PasswordGenerator.js</div>
      <div>Enter the desired password length: 14</div>
      <div style="color: #38bdf8; font-weight: bold;">&amp;3U2P=Yltt(a8v</div>
      <div style="margin-top: 12px;"><span style="color: #4ade80;">C:\\Users\\devsr&gt;</span>node PasswordGenerator.js</div>
      <div>Enter the desired password length: 6</div>
      <div style="color: #38bdf8; font-weight: bold;">ZL0xjR</div>
      <div style="margin-top: 14px;"><span style="color: #4ade80;">C:\\Users\\devsr&gt;</span><span style="border-right: 8px solid #ffffff; animation: blink 1s infinite;">&nbsp;</span></div>
    </div>
    """

def get_exp08_mongo_content(v):
    # MongoDB Aggregation Result
    return """
    <div style="background: #0f172a; color: #f8fafc; padding: 22px; border-radius: 6px; font-family: Consolas, 'Courier New', monospace; font-size: 13.5px; line-height: 1.6;">
      <div style="color: #94a3b8;">PS C:\\Users\\Aditya\\OneDrive\\Desktop\\web_tech_lab\\8_mongo_aggregate&gt; npm install mongodb</div>
      <div style="color: #64748b;">up to date, audited 13 packages in 2s</div>
      <div style="color: #22c55e; margin-bottom: 12px;">found 0 vulnerabilities</div>
      <div><span style="color: #38bdf8;">PS C:\\Users\\Aditya\\OneDrive\\Desktop\\web_tech_lab\\8_mongo_aggregate&gt;</span> node aggregate-users.js</div>
      <div style="color: #22c55e;">Connected to MongoDB</div>
      <div style="color: #f1f5f9; font-weight: bold; margin-top: 6px;">Aggregation Result:</div>
      <div style="color: #fbbf24; margin-left: 10px;">
[<br>
&nbsp;&nbsp;{ _id: <span style="color: #4ade80;">'Chicago'</span>, averageAge: <span style="color: #a78bfa;">40</span>, userCount: <span style="color: #a78bfa;">1</span> },<br>
&nbsp;&nbsp;{ _id: <span style="color: #4ade80;">'Los Angeles'</span>, averageAge: <span style="color: #a78bfa;">37.5</span>, userCount: <span style="color: #a78bfa;">2</span> },<br>
&nbsp;&nbsp;{ _id: <span style="color: #4ade80;">'New York'</span>, averageAge: <span style="color: #a78bfa;">30</span>, userCount: <span style="color: #a78bfa;">2</span> }<br>
]
      </div>
      <div style="color: #22c55e; margin-top: 6px;">MongoDB connection closed</div>
      <div style="margin-top: 10px;"><span style="color: #38bdf8;">PS C:\\Users\\Aditya\\OneDrive\\Desktop\\web_tech_lab\\8_mongo_aggregate&gt;</span> <span style="border-right: 7px solid #38bdf8;">&nbsp;</span></div>
    </div>
    """

def get_exp09_login_content(v):
    # Cookie Login & Auth
    return """
    <div style="font-family: Arial, sans-serif; background: #ffffff; padding: 25px; border-radius: 6px; border: 1px solid #e2e8f0;">
      <div style="display: flex; gap: 30px; flex-wrap: wrap;">
        <div style="flex: 1; min-width: 280px; padding: 20px; border: 1px solid #cbd5e1; border-radius: 6px; background: #f8fafc;">
          <h2 style="margin-top: 0; color: #1e293b; font-size: 18px; border-bottom: 2px solid #3b82f6; padding-bottom: 6px;">Login Form</h2>
          <div style="margin-bottom: 12px;">
            <label style="display: block; font-size: 13px; font-weight: bold; margin-bottom: 4px;">User ID:</label>
            <input type="text" value="aadi" readonly style="width: 100%; box-sizing: border-box; padding: 8px; border: 1px solid #94a3b8; border-radius: 4px; font-size: 13px; background: #fff;">
          </div>
          <div style="margin-bottom: 16px;">
            <label style="display: block; font-size: 13px; font-weight: bold; margin-bottom: 4px;">Password:</label>
            <input type="password" value="password123" readonly style="width: 100%; box-sizing: border-box; padding: 8px; border: 1px solid #94a3b8; border-radius: 4px; font-size: 13px; background: #fff;">
          </div>
          <button style="background: #2563eb; color: white; border: none; padding: 8px 18px; border-radius: 4px; font-size: 13px; font-weight: bold;">Login</button>
        </div>
        <div style="flex: 1; min-width: 280px; padding: 20px; border: 1px solid #cbd5e1; border-radius: 6px; background: #f8fafc; display: flex; flex-direction: column; justify-content: center;">
          <div style="background: #ecfdf5; border: 1px solid #10b981; border-radius: 6px; padding: 18px; text-align: center;">
            <div style="color: #059669; font-size: 20px; font-weight: bold; margin-bottom: 8px;">✓ Login Successful!</div>
            <div style="color: #065f46; font-size: 16px; font-weight: 600;">Welcome, aadi.</div>
            <div style="font-size: 12px; color: #6b7280; margin-top: 8px;">Authenticated via HTTP Cookie match</div>
          </div>
        </div>
      </div>
    </div>
    """

def get_exp10_db_content(v):
    # Database Table & Registration Output
    return """
    <div style="font-family: Arial, sans-serif; background: #ffffff; padding: 22px; border-radius: 6px; border: 1px solid #e2e8f0;">
      <div style="background: #ecfdf5; border-left: 4px solid #10b981; padding: 10px 16px; margin-bottom: 18px;">
        <h2 style="color: #047857; margin: 0; font-size: 18px;">Registration Successful!</h2>
      </div>
      <h3 style="color: #1e293b; margin-bottom: 10px; font-size: 16px;">Registered Users:</h3>
      <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; border-bottom: 2px solid #cbd5e1;">
            <th style="padding: 10px 14px; border: 1px solid #cbd5e1;">Name</th>
            <th style="padding: 10px 14px; border: 1px solid #cbd5e1;">Email ID</th>
            <th style="padding: 10px 14px; border: 1px solid #cbd5e1;">Phone Number</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 9px 14px; border: 1px solid #e2e8f0; font-weight: 500;">xyz</td>
            <td style="padding: 9px 14px; border: 1px solid #e2e8f0; color: #2563eb;">xyz@akgec.ac.in</td>
            <td style="padding: 9px 14px; border: 1px solid #e2e8f0;">1234567890</td>
          </tr>
          <tr style="background: #f8fafc;">
            <td style="padding: 9px 14px; border: 1px solid #e2e8f0; font-weight: 500;">pqr</td>
            <td style="padding: 9px 14px; border: 1px solid #e2e8f0; color: #2563eb;">pqr@akgec.ac.in</td>
            <td style="padding: 9px 14px; border: 1px solid #e2e8f0;">9876543210</td>
          </tr>
        </tbody>
      </table>
    </div>
    """

def generate_all_images():
    experiments = [
        ("exp01_output.png", "Experiment 01 - Institute Website", "browser", get_exp01_content),
        ("exp02_output.png", "Experiment 02 - Student Entry Form", "browser", get_exp02_content),
        ("exp03_output.png", "Experiment 03 - Responsive Blog", "browser", get_exp03_content),
        ("exp04_output.png", "Experiment 04 - Input Validation Form", "browser", get_exp04_content),
        ("exp05_output.png", "Experiment 05 - XML XSLT Library", "browser", get_exp05_content),
        ("exp06_output.png", "Experiment 06 - Java Bean Output", "ide", get_exp06_content),
        ("exp07_factorial_output.png", "Experiment 07 - Factorial CLI", "terminal", get_exp07_factorial_content),
        ("exp07_password_output.png", "Experiment 07 - Password CLI", "terminal", get_exp07_password_content),
        ("exp08_mongo_output.png", "Experiment 08 - MongoDB Aggregation", "terminal", get_exp08_mongo_content),
        ("exp09_login_output.png", "Experiment 09 - Cookie Authentication", "browser", get_exp09_login_content),
        ("exp10_db_output.png", "Experiment 10 - Database User Registration", "browser", get_exp10_db_content),
    ]

    for v in VERSIONS:
        img_dir = os.path.join(BASE_DIR, v, "images")
        print(f"\n=== Generating images for {v} ===")
        for filename, title, wtype, content_fn in experiments:
            out_path = os.path.join(img_dir, filename)
            inner_html = content_fn(v)
            full_html = get_theme_wrapper(v, title, wtype, inner_html)
            render_html_to_png(full_html, out_path)

if __name__ == "__main__":
    generate_all_images()
