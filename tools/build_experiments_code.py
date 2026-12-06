import os

BASE_DIR = os.path.abspath("output")

# Style definitions for 5 versions:
# 1. Professional Academic: Formal academic header docstrings, 4-space indent, explicit variable typing, classic Java Bean and procedural JS conventions.
# 2. Modern Developer: ES6+ syntax, modern CSS custom properties, JSDoc, modular organization, async/await clean patterns.
# 3. Minimal & Premium: Swiss design, pristine 2-space indentation, concise self-documenting code, elegant brevity while 100% complete.
# 4. Colorful Educational: Step-by-step beginner friendly annotations, key concept callouts, pedagogical comments explaining every construct.
# 5. Creative Technical: Systems architecture style, cyberpunk telemetry headers, robust defensive blocks, telemetry tags.

def get_exp01_html(v_num):
    if v_num == 1:
        return """<!DOCTYPE html>
<html lang="en">
<head>
    <!--
      Institution: Raj Kumar Goel Institute of Technology, Ghaziabad
      Department: Department of Computer Science & Engineering
      Course: Web Technology Lab (BCS 552)
      Experiment 01: Institute Website with Departmental Information
    -->
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Institute Website</title>
    <link rel="StyleSheet" href="Style.css">
</head>
<body>
    <header>
        <h1>Raj Kumar Goel Institute Of Technology</h1>
    </header>

    <nav>
        <a href="home">Home</a>
        <a href="departments">Departments</a>
        <a href="contact">Contact</a>
    </nav>

    <div class="container" id="departments">
        <h2>Departmental Information</h2>

        <section>
            <h3>Computer Science</h3>
            <p>The Computer Science department focuses on the study of computing, programming, and data analysis. Our courses cover various topics including algorithms, artificial intelligence, and software engineering.</p>
        </section>

        <section>
            <h3>Mechanical Engineering</h3>
            <p>The Mechanical Engineering department offers a comprehensive curriculum that includes mechanics, thermodynamics, and materials science. Students gain hands-on experience through labs and projects.</p>
        </section>

        <section>
            <h3>Electrical Engineering</h3>
            <p>The Electrical Engineering department emphasizes the study of electrical systems and electronics. Courses include circuit analysis, signal processing, and renewable energy systems.</p>
        </section>

        <section>
            <h3>Civil Engineering</h3>
            <p>The Civil Engineering department prepares students to design and construct infrastructure projects such as buildings, bridges, and roads. We emphasize sustainable practices and innovative materials.</p>
        </section>
    </div>

    <footer>
        <p>&copy; 2024 Raj Kumar Goel Institute Of Technology. All Rights Reserved.</p>
    </footer>
</body>
</html>"""
    elif v_num == 2:
        return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="RKGIT Institute Portal - Web Technology Lab">
    <title>Institute Website</title>
    <link rel="StyleSheet" href="Style.css">
</head>
<body class="site-body">
    <header class="site-header">
        <h1>Raj Kumar Goel Institute Of Technology</h1>
    </header>

    <nav class="site-nav">
        <a href="home" class="nav-link">Home</a>
        <a href="departments" class="nav-link active">Departments</a>
        <a href="contact" class="nav-link">Contact</a>
    </nav>

    <main class="container" id="departments">
        <h2>Departmental Information</h2>

        <section class="dept-card">
            <h3>Computer Science</h3>
            <p>The Computer Science department focuses on the study of computing, programming, and data analysis. Our courses cover various topics including algorithms, artificial intelligence, and software engineering.</p>
        </section>

        <section class="dept-card">
            <h3>Mechanical Engineering</h3>
            <p>The Mechanical Engineering department offers a comprehensive curriculum that includes mechanics, thermodynamics, and materials science. Students gain hands-on experience through labs and projects.</p>
        </section>

        <section class="dept-card">
            <h3>Electrical Engineering</h3>
            <p>The Electrical Engineering department emphasizes the study of electrical systems and electronics. Courses include circuit analysis, signal processing, and renewable energy systems.</p>
        </section>

        <section class="dept-card">
            <h3>Civil Engineering</h3>
            <p>The Civil Engineering department prepares students to design and construct infrastructure projects such as buildings, bridges, and roads. We emphasize sustainable practices and innovative materials.</p>
        </section>
    </main>

    <footer class="site-footer">
        <p>&copy; 2024 Raj Kumar Goel Institute Of Technology. All Rights Reserved.</p>
    </footer>
</body>
</html>"""
    elif v_num == 3:
        return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Institute Website</title>
  <link rel="StyleSheet" href="Style.css">
</head>
<body>
  <header>
    <h1>Raj Kumar Goel Institute Of Technology</h1>
  </header>

  <nav>
    <a href="home">Home</a>
    <a href="departments">Departments</a>
    <a href="contact">Contact</a>
  </nav>

  <div class="container" id="departments">
    <h2>Departmental Information</h2>

    <section>
      <h3>Computer Science</h3>
      <p>The Computer Science department focuses on the study of computing, programming, and data analysis. Our courses cover various topics including algorithms, artificial intelligence, and software engineering.</p>
    </section>

    <section>
      <h3>Mechanical Engineering</h3>
      <p>The Mechanical Engineering department offers a comprehensive curriculum that includes mechanics, thermodynamics, and materials science. Students gain hands-on experience through labs and projects.</p>
    </section>

    <section>
      <h3>Electrical Engineering</h3>
      <p>The Electrical Engineering department emphasizes the study of electrical systems and electronics. Courses include circuit analysis, signal processing, and renewable energy systems.</p>
    </section>

    <section>
      <h3>Civil Engineering</h3>
      <p>The Civil Engineering department prepares students to design and construct infrastructure projects such as buildings, bridges, and roads. We emphasize sustainable practices and innovative materials.</p>
    </section>
  </div>

  <footer>
    <p>&copy; 2024 Raj Kumar Goel Institute Of Technology. All Rights Reserved.</p>
  </footer>
</body>
</html>"""
    elif v_num == 4:
        return """<!DOCTYPE html>
<html lang="en">
<head>
    <!-- Lesson 1: Semantic Web Architecture & Institutional Portal Design -->
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Institute Website</title>
    <link rel="StyleSheet" href="Style.css">
</head>
<body>
    <!-- [HEADER SECTION]: Primary Branding & Institution Title -->
    <header>
        <h1>Raj Kumar Goel Institute Of Technology</h1>
    </header>

    <!-- [NAVIGATION SECTION]: Hyperlink Controls -->
    <nav>
        <a href="home">Home</a>
        <a href="departments">Departments</a>
        <a href="contact">Contact</a>
    </nav>

    <!-- [MAIN CONTENT CONTAINER]: Departmental Details -->
    <div class="container" id="departments">
        <h2>Departmental Information</h2>

        <!-- Module 1: Computer Science Engineering -->
        <section>
            <h3>Computer Science</h3>
            <p>The Computer Science department focuses on the study of computing, programming, and data analysis. Our courses cover various topics including algorithms, artificial intelligence, and software engineering.</p>
        </section>

        <!-- Module 2: Mechanical Engineering -->
        <section>
            <h3>Mechanical Engineering</h3>
            <p>The Mechanical Engineering department offers a comprehensive curriculum that includes mechanics, thermodynamics, and materials science. Students gain hands-on experience through labs and projects.</p>
        </section>

        <!-- Module 3: Electrical Engineering -->
        <section>
            <h3>Electrical Engineering</h3>
            <p>The Electrical Engineering department emphasizes the study of electrical systems and electronics. Courses include circuit analysis, signal processing, and renewable energy systems.</p>
        </section>

        <!-- Module 4: Civil Engineering -->
        <section>
            <h3>Civil Engineering</h3>
            <p>The Civil Engineering department prepares students to design and construct infrastructure projects such as buildings, bridges, and roads. We emphasize sustainable practices and innovative materials.</p>
        </section>
    </div>

    <!-- [FOOTER SECTION]: Copyright and Attribution -->
    <footer>
        <p>&copy; 2024 Raj Kumar Goel Institute Of Technology. All Rights Reserved.</p>
    </footer>
</body>
</html>"""
    else: # v_num == 5
        return """<!DOCTYPE html>
<html lang="en">
<head>
    <!-- [SYS::METADATA::RKGIT_CORE_PORTAL] -->
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Institute Website</title>
    <link rel="StyleSheet" href="Style.css">
</head>
<body data-system="rkgit-net">
    <header class="hud-header">
        <h1>Raj Kumar Goel Institute Of Technology</h1>
    </header>

    <nav class="hud-nav">
        <a href="home" data-route="root">Home</a>
        <a href="departments" data-route="dept" class="active">Departments</a>
        <a href="contact" data-route="comm">Contact</a>
    </nav>

    <div class="container" id="departments">
        <h2>Departmental Information</h2>

        <section class="sector-node" data-sector="cs">
            <h3>Computer Science</h3>
            <p>The Computer Science department focuses on the study of computing, programming, and data analysis. Our courses cover various topics including algorithms, artificial intelligence, and software engineering.</p>
        </section>

        <section class="sector-node" data-sector="me">
            <h3>Mechanical Engineering</h3>
            <p>The Mechanical Engineering department offers a comprehensive curriculum that includes mechanics, thermodynamics, and materials science. Students gain hands-on experience through labs and projects.</p>
        </section>

        <section class="sector-node" data-sector="ee">
            <h3>Electrical Engineering</h3>
            <p>The Electrical Engineering department emphasizes the study of electrical systems and electronics. Courses include circuit analysis, signal processing, and renewable energy systems.</p>
        </section>

        <section class="sector-node" data-sector="ce">
            <h3>Civil Engineering</h3>
            <p>The Civil Engineering department prepares students to design and construct infrastructure projects such as buildings, bridges, and roads. We emphasize sustainable practices and innovative materials.</p>
        </section>
    </div>

    <footer class="hud-footer">
        <p>&copy; 2024 Raj Kumar Goel Institute Of Technology. All Rights Reserved.</p>
    </footer>
</body>
</html>"""

def get_exp01_css(v_num):
    if v_num == 1:
        return """/*
 * Institute: Raj Kumar Goel Institute of Technology
 * Department of Computer Science & Engineering
 * Experiment 01: Stylesheet for Institutional Website
 */

body {
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 0;
    background-color: #f4f4f4;
}

header {
    background: #007BFF;
    color: white;
    padding: 10px 0;
    text-align: center;
}

nav {
    background: #333;
    color: white;
    padding: 10px;
    text-align: center;
}

nav a {
    color: white;
    padding: 10px 20px;
    text-decoration: none;
}

nav a:hover {
    background: #575757;
}

.container {
    max-width: 800px;
    margin: 20px auto;
    padding: 20px;
    background: white;
    box-shadow: 0 0 10px rgba(0,0,0,0.1);
}

h2 {
    color: #007BFF;
}

footer {
    text-align: center;
    padding: 10px;
    background: #333;
    color: white;
    position: relative;
    bottom: 0;
    width: 100%;
}
"""
    elif v_num == 2:
        return """:root {
    --primary-color: #007BFF;
    --primary-hover: #0056b3;
    --nav-bg: #1f2937;
    --nav-hover: #374151;
    --body-bg: #f3f4f6;
    --card-bg: #ffffff;
    --text-primary: #111827;
    --text-secondary: #4b5563;
    --shadow-card: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
    --radius-md: 8px;
}

body {
    font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    margin: 0;
    padding: 0;
    background-color: var(--body-bg);
    color: var(--text-primary);
}

header {
    background: var(--primary-color);
    color: white;
    padding: 16px 0;
    text-align: center;
}

nav {
    background: var(--nav-bg);
    color: white;
    padding: 12px;
    text-align: center;
    display: flex;
    justify-content: center;
    gap: 8px;
}

nav a {
    color: white;
    padding: 8px 20px;
    text-decoration: none;
    border-radius: 4px;
    transition: background-color 0.2s ease;
}

nav a:hover {
    background: var(--nav-hover);
}

.container {
    max-width: 800px;
    margin: 30px auto;
    padding: 30px;
    background: var(--card-bg);
    box-shadow: var(--shadow-card);
    border-radius: var(--radius-md);
}

h2 {
    color: var(--primary-color);
    margin-top: 0;
    border-bottom: 2px solid #e5e7eb;
    padding-bottom: 8px;
}

footer {
    text-align: center;
    padding: 16px;
    background: var(--nav-bg);
    color: white;
    position: relative;
    bottom: 0;
    width: 100%;
    margin-top: 40px;
}
"""
    elif v_num == 3:
        return """body {
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
  margin: 0;
  padding: 0;
  background-color: #fafafa;
  color: #171717;
  line-height: 1.6;
}

header {
  background: #007BFF;
  color: #ffffff;
  padding: 24px 0;
  text-align: center;
  font-weight: 500;
}

nav {
  background: #262626;
  color: #ffffff;
  padding: 10px;
  text-align: center;
}

nav a {
  color: #ffffff;
  padding: 8px 18px;
  text-decoration: none;
  font-size: 14px;
  letter-spacing: 0.3px;
}

nav a:hover {
  background: #404040;
}

.container {
  max-width: 780px;
  margin: 40px auto;
  padding: 40px;
  background: #ffffff;
  border: 1px solid #e5e5e5;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

h2 {
  color: #007BFF;
  font-weight: 600;
  margin-top: 0;
  margin-bottom: 24px;
}

section {
  margin-bottom: 24px;
}

h3 {
  font-size: 17px;
  margin-bottom: 6px;
  color: #262626;
}

p {
  color: #525252;
  margin: 0;
}

footer {
  text-align: center;
  padding: 20px;
  background: #262626;
  color: #a3a3a3;
  font-size: 13px;
  width: 100%;
}
"""
    elif v_num == 4:
        return """/* ============================================================
   EDUCATIONAL STYLESHEET: RKGIT INSTITUTIONAL WEB PORTAL
   Concept: Modern layout hierarchy, clear contrast, and cards
   ============================================================ */

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    margin: 0;
    padding: 0;
    background-color: #f0f7ff;
    color: #1f2937;
}

header {
    background: linear-gradient(135deg, #007BFF 0%, #0056b3 100%);
    color: white;
    padding: 20px 0;
    text-align: center;
    box-shadow: 0 4px 6px -1px rgba(0, 123, 255, 0.2);
}

nav {
    background: #1e293b;
    color: white;
    padding: 12px;
    text-align: center;
}

nav a {
    color: #f1f5f9;
    padding: 8px 22px;
    text-decoration: none;
    font-weight: 500;
    border-radius: 20px;
    transition: all 0.25s ease;
}

nav a:hover {
    background: #007BFF;
    color: #ffffff;
}

.container {
    max-width: 820px;
    margin: 30px auto;
    padding: 30px;
    background: white;
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1);
    border-radius: 12px;
    border-top: 4px solid #007BFF;
}

h2 {
    color: #007BFF;
    font-size: 24px;
    margin-top: 0;
}

section {
    background: #f8fafc;
    border-left: 4px solid #38bdf8;
    padding: 14px 18px;
    margin-bottom: 16px;
    border-radius: 0 8px 8px 0;
}

h3 {
    margin-top: 0;
    color: #0f172a;
}

footer {
    text-align: center;
    padding: 16px;
    background: #1e293b;
    color: #94a3b8;
    position: relative;
    bottom: 0;
    width: 100%;
}
"""
    else: # v_num == 5
        return """/* ============================================================
   SYS::THEME::CREATIVE_TECHNICAL :: RKGIT PORTAL MODULE
   ============================================================ */

:root {
    --bg-dark: #0a0e17;
    --neon-blue: #007BFF;
    --neon-cyan: #00f0ff;
    --text-bright: #e2e8f0;
    --text-dim: #94a3b8;
    --panel-border: rgba(0, 123, 255, 0.35);
}

body {
    font-family: 'Space Grotesk', -apple-system, sans-serif;
    margin: 0;
    padding: 0;
    background-color: var(--bg-dark);
    color: var(--text-bright);
}

header {
    background: linear-gradient(90deg, #051937, #007BFF, #004d7a);
    color: white;
    padding: 16px 0;
    text-align: center;
    border-bottom: 2px solid var(--neon-cyan);
    letter-spacing: 0.5px;
}

nav {
    background: #0f172a;
    color: white;
    padding: 12px;
    text-align: center;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

nav a {
    color: var(--text-dim);
    padding: 8px 20px;
    text-decoration: none;
    font-family: monospace;
    transition: color 0.2s, background 0.2s;
}

nav a:hover, nav a.active {
    color: var(--neon-cyan);
    background: rgba(0, 240, 255, 0.1);
    border-radius: 4px;
}

.container {
    max-width: 820px;
    margin: 30px auto;
    padding: 30px;
    background: #111827;
    box-shadow: 0 0 20px rgba(0, 123, 255, 0.2);
    border: 1px solid var(--panel-border);
    border-radius: 8px;
}

h2 {
    color: var(--neon-cyan);
    font-family: monospace;
    border-bottom: 1px solid var(--panel-border);
    padding-bottom: 10px;
    margin-top: 0;
}

section {
    background: rgba(15, 23, 42, 0.6);
    border: 1px solid rgba(0, 240, 255, 0.15);
    padding: 16px;
    margin-bottom: 16px;
    border-radius: 6px;
}

h3 {
    color: #38bdf8;
    margin-top: 0;
}

p {
    color: var(--text-dim);
    line-height: 1.6;
}

footer {
    text-align: center;
    padding: 16px;
    background: #0f172a;
    color: #64748b;
    border-top: 1px solid var(--panel-border);
    font-size: 13px;
}
"""

print("Code builder module part 1 defined.")
