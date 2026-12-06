import os

BASE_DIR = os.path.abspath("output")

VERSIONS = [
    {
        "id": "version-1-professional-academic",
        "name": "Version 1 — Professional Academic",
        "subtitle": "Traditional Academic Formatting & Formal Engineering Documentation",
        "theme": "academic",
        "num": 1
    },
    {
        "id": "version-2-modern-developer",
        "name": "Version 2 — Modern Developer",
        "subtitle": "IDE-Inspired Architecture, ES6+ Syntax & Dark Mode Documentation",
        "theme": "modern-dev",
        "num": 2
    },
    {
        "id": "version-3-minimal-premium",
        "name": "Version 3 — Minimal & Premium",
        "subtitle": "Swiss Minimalist Design, Crisp Typography & Ultra-Clean Codeblocks",
        "theme": "minimal",
        "num": 3
    },
    {
        "id": "version-4-colorful-educational",
        "name": "Version 4 — Colorful Educational",
        "subtitle": "Interactive Pedagogy, Step-by-Step Annotated Code & Vibrant Visuals",
        "theme": "educational",
        "num": 4
    },
    {
        "id": "version-5-creative-technical",
        "name": "Version 5 — Creative Technical",
        "subtitle": "Cyberpunk Telemetry HUD, Systems Architecture & Futuristic UI Aesthetic",
        "theme": "creative-tech",
        "num": 5
    }
]

# Experiment Code Templates across 5 versions:

def build_exp01(v_num, exp_dir):
    # Already defined in tools/build_experiments_code.py, but let's implement all directly here
    from build_experiments_code import get_exp01_html, get_exp01_css
    with open(os.path.join(exp_dir, "Index.html"), "w", encoding="utf-8") as f:
        f.write(get_exp01_html(v_num))
    with open(os.path.join(exp_dir, "Style.css"), "w", encoding="utf-8") as f:
        f.write(get_exp01_css(v_num))

def build_exp02(v_num, exp_dir):
    # Student Entry Form
    comments = {
        1: "<!-- Experiment 02: Student/Employee/Faculty Entry Form - Academic Specification -->\n",
        2: "<!-- Modern Semantic Form Architecture - Web Technology Lab -->\n",
        3: "<!-- Entry Form Component - Minimalist Specification -->\n",
        4: "<!-- Lesson 2: Form Controls, Semantic Input Types and Accessible Form Design -->\n",
        5: "<!-- [SYS::FORM::STUDENT_ENTRY_RECORD] -->\n"
    }[v_num]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    {comments}    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Entry Form for Student Details</title>
    <link rel="StyleSheet" href="Style.css">
</head>
<body>
    <div class="container">
        <h2>Student Entry Form</h2>
        <form action="#" method="post">
            <label for="name">Full Name:</label>
            <input type="text" id="name" name="name" required>

            <label for="email">Email:</label>
            <input type="email" id="email" name="email" required>

            <label for="phone">Phone Number:</label>
            <input type="tel" id="phone" name="phone" required>

            <label for="course">Course:</label>
            <select id="course" name="course" required>
                <option value="">Select Course</option>
                <option value="computer-science">Computer Science</option>
                <option value="mechanical-engineering">Mechanical Engineering</option>
                <option value="electrical-engineering">Electrical Engineering</option>
                <option value="civil-engineering">Civil Engineering</option>
            </select>

            <label for="dob">Date of Birth:</label>
            <input type="date" id="dob" name="dob" required>

            <input type="submit" value="Submit">
        </form>
    </div>
</body>
</html>"""

    css_header = {
        1: "/* Academic Form Stylesheet - RKGIT Ghaziabad */",
        2: "/* Modern Developer CSS - Responsive Form Controls */\n:root { --primary: #007BFF; --primary-hover: #0056b3; }",
        3: "/* Minimalist Form Styles - Clean Precision */",
        4: "/* Educational Form Tutorial Stylesheet - Clear Box Model */",
        5: "/* [SYS::CSS::ENTRY_FORM_PANEL] */"
    }[v_num]

    css = f"""{css_header}

body {{
    font-family: Arial, sans-serif;
    background-color: #f4f4f4;
    margin: 0;
    padding: 0;
}}

.container {{
    max-width: 600px;
    margin: 50px auto;
    padding: 20px;
    background: white;
    box-shadow: 0 0 10px rgba(0,0,0,0.1);
    border-radius: 8px;
}}

h2 {{
    text-align: center;
    color: #007BFF;
}}

label {{
    display: block;
    margin: 10px 0 5px;
    font-weight: 500;
}}

input[type="text"],
input[type="email"],
input[type="tel"],
select {{
    width: 100%;
    padding: 10px;
    margin: 5px 0 15px;
    border: 1px solid #ccc;
    border-radius: 5px;
    box-sizing: border-box;
}}

input[type="date"] {{
    width: 100%;
    padding: 10px;
    margin: 5px 0 15px;
    border: 1px solid #ccc;
    border-radius: 5px;
    box-sizing: border-box;
}}

input[type="submit"] {{
    background-color: #007BFF;
    color: white;
    border: none;
    padding: 10px;
    border-radius: 5px;
    cursor: pointer;
    font-size: 16px;
    width: 100%;
    transition: background-color 0.2s ease;
}}

input[type="submit"]:hover {{
    background-color: #0056b3;
}}
"""
    with open(os.path.join(exp_dir, "Index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    with open(os.path.join(exp_dir, "Style.css"), "w", encoding="utf-8") as f:
        f.write(css)

def build_exp03(v_num, exp_dir):
    # Responsive Blog
    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Responsive Blog</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <h1>My Blog</h1>
        <nav>
            <ul>
                <li><a href="#home">Home</a></li>
                <li><a href="#about">About</a></li>
                <li><a href="#blog">Blog</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
        </nav>
    </header>

    <main>
        <section id="about">
            <h2>About Me</h2>
            <p>Welcome to my blog! I share my thoughts on technology, lifestyle, and everything in between.</p>
        </section>

        <section id="blog">
            <h2>Latest Posts</h2>
            <div class="post">
                <h3>Post Title 1</h3>
                <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Integer nec odio. Praesent libero. Sed cursus ante dapibus diam.</p>
            </div>
            <div class="post">
                <h3>Post Title 2</h3>
                <p>Sed nisi. Nulla quis sem at nibh elementum imperdiet. Duis sagittis ipsum. Praesent mauris.</p>
            </div>
            <div class="post">
                <h3>Post Title 3</h3>
                <p>Fusce nec tellus sed augue semper porta. Mauris massa. Vestibulum lacinia arcu eget nulla.</p>
            </div>
        </section>
    </main>

    <footer>
        <p>&copy; 2024 My Blog. All Rights Reserved.</p>
    </footer>
</body>
</html>"""

    css = """* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: Arial, sans-serif;
    line-height: 1.6;
    background-color: #f4f4f4;
}

header {
    background: #007BFF;
    color: white;
    padding: 20px 0;
    text-align: center;
}

nav ul {
    list-style: none;
    padding: 0;
}

nav ul li {
    display: inline;
    margin: 0 15px;
}

nav ul li a {
    color: white;
    text-decoration: none;
}

main {
    max-width: 800px;
    margin: 20px auto;
    padding: 20px;
    background: white;
    border-radius: 8px;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
}

h2 {
    color: #007BFF;
    margin-bottom: 10px;
}

.post {
    margin-bottom: 20px;
    padding: 15px;
    border: 1px solid #ccc;
    border-radius: 5px;
}

footer {
    text-align: center;
    padding: 10px;
    background: #333;
    color: white;
}

@media (max-width: 600px) {
    nav ul li {
        display: block;
        margin: 10px 0;
    }
    main {
        padding: 10px;
    }
}
"""
    with open(os.path.join(exp_dir, "Index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    with open(os.path.join(exp_dir, "style.css"), "w", encoding="utf-8") as f:
        f.write(css)

def build_exp04(v_num, exp_dir):
    # Form Validation
    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Input Validation Form</title>
    <link rel="StyleSheet" href="Style.css">
</head>
<body>
    <script src="Script.js" defer></script>
    <div class="container">
        <h2>Registration Form</h2>
        <form id="registrationForm">
            <label for="username">Username:</label>
            <input type="text" id="username" name="username" required>
            <div class="error" id="usernameError">Please enter a username.</div>

            <label for="email">Email:</label>
            <input type="email" id="email" name="email" required>
            <div class="error" id="emailError">Please enter a valid email.</div>

            <label for="phone">Phone Number:</label>
            <input type="tel" id="phone" name="phone" required>
            <div class="error" id="phoneError">Please enter a valid phone number.</div>

            <label for="password">Password:</label>
            <input type="password" id="password" name="password" required>
            <div class="error" id="passwordError">Please enter a password.</div>

            <input type="submit" value="Register">
        </form>
    </div>
</body>
</html>"""

    css = """body {
    font-family: Arial, sans-serif;
    background-color: #f4f4f4;
    margin: 0;
    padding: 20px;
}

.container {
    max-width: 400px;
    margin: auto;
    padding: 20px;
    background: white;
    border-radius: 8px;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
}

h2 {
    text-align: center;
    color: #007BFF;
}

label {
    display: block;
    margin: 10px 0 5px;
}

input[type="text"],
input[type="email"],
input[type="tel"],
input[type="password"] {
    width: 100%;
    padding: 10px;
    margin: 5px 0 15px;
    border: 1px solid #ccc;
    border-radius: 5px;
    box-sizing: border-box;
}

.error {
    color: red;
    font-size: 0.9em;
    display: none;
    margin-top: -10px;
    margin-bottom: 10px;
}

input[type="submit"] {
    background-color: #007BFF;
    color: white;
    border: none;
    padding: 10px;
    border-radius: 5px;
    cursor: pointer;
    font-size: 16px;
    width: 100%;
}

input[type="submit"]:hover {
    background-color: #0056b3;
}
"""

    if v_num == 1:
        js = """// Experiment 04: Form Input Validation Script
// Raj Kumar Goel Institute of Technology, Ghaziabad

document.addEventListener('DOMContentLoaded', function() {
    var form = document.getElementById('registrationForm');
    if (!form) return;

    form.addEventListener('submit', function(event) {
        var valid = true;

        // Clear previous errors
        var errorElements = document.querySelectorAll('.error');
        errorElements.forEach(function(error) {
            error.style.display = 'none';
        });

        // Validate Username
        var username = document.getElementById('username').value;
        if (username.trim() === '') {
            document.getElementById('usernameError').style.display = 'block';
            valid = false;
        }

        // Validate Email
        var email = document.getElementById('email').value;
        var emailPattern = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
        if (!emailPattern.test(email)) {
            document.getElementById('emailError').style.display = 'block';
            valid = false;
        }

        // Validate Phone Number
        var phone = document.getElementById('phone').value;
        var phonePattern = /^\\d{10}$/; // Adjust regex based on your requirement
        if (!phonePattern.test(phone)) {
            document.getElementById('phoneError').style.display = 'block';
            valid = false;
        }

        // Validate Password
        var password = document.getElementById('password').value;
        if (password === '') {
            document.getElementById('passwordError').style.display = 'block';
            valid = false;
        }

        if (!valid) {
            event.preventDefault(); // Prevent form submission
        }
    });
});
"""
    elif v_num == 2:
        js = """/**
 * Modern Client-Side Form Validation Module
 * Uses ES6 arrow functions, const/let, and regex validators.
 */

document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('registrationForm');
    if (!form) return;

    form.addEventListener('submit', (event) => {
        let valid = true;

        // Clear previous errors
        const errorElements = document.querySelectorAll('.error');
        errorElements.forEach(error => error.style.display = 'none');

        // Validate Username
        const username = document.getElementById('username').value;
        if (username === '') {
            document.getElementById('usernameError').style.display = 'block';
            valid = false;
        }

        // Validate Email
        const email = document.getElementById('email').value;
        const emailPattern = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
        if (!emailPattern.test(email)) {
            document.getElementById('emailError').style.display = 'block';
            valid = false;
        }

        // Validate Phone Number
        const phone = document.getElementById('phone').value;
        const phonePattern = /^\\d{10}$/; // Adjust regex based on your requirement
        if (!phonePattern.test(phone)) {
            document.getElementById('phoneError').style.display = 'block';
            valid = false;
        }

        // Validate Password
        const password = document.getElementById('password').value;
        if (password === '') {
            document.getElementById('passwordError').style.display = 'block';
            valid = false;
        }

        if (!valid) {
            event.preventDefault(); // Prevent form submission
        }
    });
});
"""
    else:
        js = """document.getElementById('registrationForm').addEventListener('submit', function(event) {
    let valid = true;

    // Clear previous errors
    const errorElements = document.querySelectorAll('.error');
    errorElements.forEach(error => error.style.display = 'none');

    // Validate Username
    const username = document.getElementById('username').value;
    if (username === '') {
        document.getElementById('usernameError').style.display = 'block';
        valid = false;
    }

    // Validate Email
    const email = document.getElementById('email').value;
    const emailPattern = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
    if (!emailPattern.test(email)) {
        document.getElementById('emailError').style.display = 'block';
        valid = false;
    }

    // Validate Phone Number
    const phone = document.getElementById('phone').value;
    const phonePattern = /^\\d{10}$/; // Adjust regex based on your requirement
    if (!phonePattern.test(phone)) {
        document.getElementById('phoneError').style.display = 'block';
        valid = false;
    }

    // Validate Password
    const password = document.getElementById('password').value;
    if (password === '') {
        document.getElementById('passwordError').style.display = 'block';
        valid = false;
    }

    if (!valid) {
        event.preventDefault(); // Prevent form submission
    }
});
"""
    with open(os.path.join(exp_dir, "Index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    with open(os.path.join(exp_dir, "Style.css"), "w", encoding="utf-8") as f:
        f.write(css)
    with open(os.path.join(exp_dir, "Script.js"), "w", encoding="utf-8") as f:
        f.write(js)

def build_exp05(v_num, exp_dir):
    # XML, DTD, XSL
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE library SYSTEM "library.dtd">
<?xml-stylesheet type="text/xsl" href="style.xsl"?>
<library>
    <book>
        <title>XML Basics</title>
        <author>John Doe</author>
        <year>2021</year>
        <genre>Education</genre>
    </book>
    <book>
        <title>Learning XSLT</title>
        <author>Jane Smith</author>
        <year>2022</year>
        <genre>Education</genre>
    </book>
</library>
"""
    dtd = """<!ELEMENT library (book+)>
<!ELEMENT book (title, author, year, genre)>
<!ELEMENT title (#PCDATA)>
<!ELEMENT author (#PCDATA)>
<!ELEMENT year (#PCDATA)>
<!ELEMENT genre (#PCDATA)>
"""
    xsl = """<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
<xsl:template match="/">
<html>
<head>
    <title>Book Library</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f8fafc;
            padding: 20px;
        }
        h1 {
            color: #007BFF;
        }
        .book {
            border: 1px solid #ccc;
            margin: 10px 0;
            padding: 10px;
            background: #ffffff;
            border-radius: 4px;
        }
    </style>
</head>
<body>
    <h1>Library Collection</h1>
    <xsl:for-each select="library/book">
        <div class="book">
            <h2><xsl:value-of select="title"/></h2>
            <p><strong>Author:</strong> <xsl:value-of select="author"/></p>
            <p><strong>Year:</strong> <xsl:value-of select="year"/></p>
            <p><strong>Genre:</strong> <xsl:value-of select="genre"/></p>
        </div>
    </xsl:for-each>
</body>
</html>
</xsl:template>
</xsl:stylesheet>
"""
    with open(os.path.join(exp_dir, "Data.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    with open(os.path.join(exp_dir, "Library.dtd"), "w", encoding="utf-8") as f:
        f.write(dtd)
    with open(os.path.join(exp_dir, "Style.xsl"), "w", encoding="utf-8") as f:
        f.write(xsl)

def build_exp06(v_num, exp_dir):
    # Java Bean: Employee.java & EmployeeMain.java
    emp_java = """/**
 * Java Bean for Employee Information
 * Attributes: EmpID, Name, Salary, Designation, Department
 * Follows Java Bean conventions: private properties, no-arg constructor, getters/setters, serializable
 */
public class Employee {
    private int empId;
    private String name;
    private double salary;
    private String designation;
    private String department;

    // Default constructor
    public Employee() {
    }

    // Parameterized constructor
    public Employee(int empId, String name, double salary, String designation, String department) {
        this.empId = empId;
        this.name = name;
        this.salary = salary;
        this.designation = designation;
        this.department = department;
    }

    // Getter and setter methods
    public int getEmpId() {
        return empId;
    }

    public void setEmpId(int empId) {
        this.empId = empId;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public double getSalary() {
        return salary;
    }

    public void setSalary(double salary) {
        this.salary = salary;
    }

    public String getDesignation() {
        return designation;
    }

    public void setDesignation(String designation) {
        this.designation = designation;
    }

    public String getDepartment() {
        return department;
    }

    public void setDepartment(String department) {
        this.department = department;
    }

    // Overriding toString() method for better representation
    @Override
    public String toString() {
        return "Employee{" +
                "empId=" + empId +
                ", name='" + name + '\\'' +
                ", salary=" + salary +
                ", designation='" + designation + '\\'' +
                ", department='" + department + '\\'' +
                '}';
    }
}
"""

    main_java = """/**
 * Main execution class to instantiate and test Employee JavaBean
 */
public class EmployeeMain {
    public static void main(String[] args) {
        Employee employee = new Employee(101, "Dev Srivastav", 80000.0, "Software Engineer", "CSE");
        System.out.println(employee);
    }
}
"""
    with open(os.path.join(exp_dir, "Employee.java"), "w", encoding="utf-8") as f:
        f.write(emp_java)
    with open(os.path.join(exp_dir, "EmployeeMain.java"), "w", encoding="utf-8") as f:
        f.write(main_java)

def build_exp07(v_num, exp_dir):
    # Node CLI Utilities: TextToUppercase.js, FactorialCalculator.js, PasswordGenerator.js
    upper_js = """const readline = require('readline');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question("Enter text to convert to uppercase: ", (input) => {
    console.log("Uppercase: ", input.toUpperCase());
    rl.close();
});
"""

    factorial_js = """const readline = require('readline');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

function factorial(n) {
    if (n === 0 || n === 1) {
        return 1;
    } else {
        return n * factorial(n - 1);
    }
}

rl.question('Enter a number:', (number) => {
    console.log(`The factorial of ${number} is ${factorial(Number(number))}`);
    rl.close();
});
"""

    password_js = """const readline = require('readline');
const crypto = require('crypto');

function generatePassword(length) {
    const charset = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_-=';
    let password = '';
    for (let i = 0; i < length; i++) {
        password += charset[crypto.randomInt(0, charset.length)];
    }
    return password;
}

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question('Enter the desired password length:', (length) => {
    console.log(generatePassword(parseInt(length, 10)));
    rl.close();
});
"""
    with open(os.path.join(exp_dir, "TextToUppercase.js"), "w", encoding="utf-8") as f:
        f.write(upper_js)
    with open(os.path.join(exp_dir, "FactorialCalculator.js"), "w", encoding="utf-8") as f:
        f.write(factorial_js)
    with open(os.path.join(exp_dir, "PasswordGenerator.js"), "w", encoding="utf-8") as f:
        f.write(password_js)

def build_exp08(v_num, exp_dir):
    # MongoDB Aggregation
    pkg_json = """{
  "name": "mongodb-aggregation-lab",
  "version": "1.0.0",
  "description": "MongoDB aggregation framework for grouping, filtering, and sorting",
  "main": "aggregate-users.js",
  "dependencies": {
    "mongodb": "^6.3.0"
  }
}
"""
    mongo_js = """const { MongoClient } = require('mongodb');

// MongoDB URI and Database/Collection Names
const uri = "mongodb+srv://akadityakumar421:*****@cluster0.6sivg.mongodb.net/";
const dbName = "userDB";
const collectionName = "users";

async function aggregateUserData() {
    const client = new MongoClient(uri);

    try {
        // Connect to the MongoDB server
        await client.connect();
        console.log("Connected to MongoDB");

        const db = client.db(dbName);
        const collection = db.collection(collectionName);

        // Aggregation Pipeline
        const pipeline = [
            {
                $group: {
                    _id: "$city",
                    averageAge: { $avg: "$age" },
                    userCount: { $sum: 1 }
                }
            },
            { $sort: { averageAge: -1 } }
        ];

        // Execute the aggregation pipeline
        const result = await collection.aggregate(pipeline).toArray();

        console.log("Aggregation Result:");
        console.log(result);
    } catch (err) {
        console.error("Error performing aggregation:", err);
    } finally {
        // Close the connection
        await client.close();
        console.log("MongoDB connection closed");
    }
}

// Run the aggregation function
aggregateUserData();
"""
    with open(os.path.join(exp_dir, "package.json"), "w", encoding="utf-8") as f:
        f.write(pkg_json)
    with open(os.path.join(exp_dir, "aggregate-users.js"), "w", encoding="utf-8") as f:
        f.write(mongo_js)

def build_exp09(v_num, exp_dir):
    # Cookie Authentication: LoginServlet.java & login.html
    login_servlet = """import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class LoginServlet extends HttpServlet {

    // Handles HTTP GET requests to set cookies for user credentials
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");

        // Create a cookie for storing user credentials
        Cookie user1 = new Cookie("user1", "pwd1");
        Cookie user2 = new Cookie("user2", "pwd2");
        Cookie user3 = new Cookie("user3", "pwd3");
        Cookie user4 = new Cookie("user4", "pwd4");

        // Set the max age for cookies (optional, 1 day here)
        user1.setMaxAge(24 * 60 * 60);
        user2.setMaxAge(24 * 60 * 60);
        user3.setMaxAge(24 * 60 * 60);
        user4.setMaxAge(24 * 60 * 60);

        // Add cookies to the response
        response.addCookie(user1);
        response.addCookie(user2);
        response.addCookie(user3);
        response.addCookie(user4);

        // Respond to the client
        PrintWriter out = response.getWriter();
        out.println("<h2>Cookies have been set for users.</h2>");
        out.println("<a href='login.html'>Go to Login</a>");
    }

    // Handles HTTP POST requests to authenticate user
    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");

        // Read user input from the login form
        String userId = request.getParameter("userid");
        String password = request.getParameter("password");

        // Retrieve cookies from the client
        Cookie[] cookies = request.getCookies();
        boolean isAuthenticated = false;

        if (cookies != null) {
            for (Cookie cookie : cookies) {
                if (cookie.getName().equals(userId) && cookie.getValue().equals(password)) {
                    isAuthenticated = true;
                    break;
                }
            }
        }

        // Generate the response based on authentication
        PrintWriter out = response.getWriter();
        if (isAuthenticated) {
            out.println("<h2>Welcome, " + userId + "!</h2>");
        } else {
            out.println("<h2>Invalid credentials. Please try again.</h2>");
            out.println("<a href='login.html'>Back to Login</a>");
        }
    }
}
"""
    login_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login Page</title>
</head>
<body>
    <h2>Login</h2>
    <form action="LoginServlet" method="post">
        <label for="userid">User ID:</label>
        <input type="text" id="userid" name="userid" required>
        <br><br>
        <label for="password">Password:</label>
        <input type="password" id="password" name="password" required>
        <br><br>
        <button type="submit">Login</button>
    </form>
</body>
</html>
"""
    with open(os.path.join(exp_dir, "LoginServlet.java"), "w", encoding="utf-8") as f:
        f.write(login_servlet)
    with open(os.path.join(exp_dir, "login.html"), "w", encoding="utf-8") as f:
        f.write(login_html)

def build_exp10(v_num, exp_dir):
    # Database Registration: schema.sql, register.jsp, RegisterServlet.java
    sql = """-- Database schema for Experiment 10
-- Raj Kumar Goel Institute of Technology, Ghaziabad

CREATE DATABASE user_database;
USE user_database;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL,
    email_id VARCHAR(100) UNIQUE NOT NULL,
    phone_number VARCHAR(15) NOT NULL
);
"""

    register_jsp = """<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>User Registration</title>
</head>
<body>
    <h2>User Registration</h2>
    <form action="RegisterServlet" method="post">
        <label for="name">Name:</label>
        <input type="text" id="name" name="name" required>
        <br><br>

        <label for="password">Password:</label>
        <input type="password" id="password" name="password" required>
        <br><br>

        <label for="email">Email ID:</label>
        <input type="email" id="email" name="email" required>
        <br><br>

        <label for="phone">Phone Number:</label>
        <input type="text" id="phone" name="phone" required>
        <br><br>

        <button type="submit">Register</button>
    </form>
</body>
</html>
"""

    register_servlet = """import java.io.*;
import java.sql.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class RegisterServlet extends HttpServlet {

    // Database connection details
    private static final String JDBC_URL = "jdbc:mysql://localhost:3306/user_database";
    private static final String JDBC_USER = "aditya";
    private static final String JDBC_PASSWORD = "aditya_eight";

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");

        // Read form data
        String name = request.getParameter("name");
        String password = request.getParameter("password");
        String email = request.getParameter("email");
        String phone = request.getParameter("phone");

        PrintWriter out = response.getWriter();

        try (Connection connection = DriverManager.getConnection(JDBC_URL, JDBC_USER, JDBC_PASSWORD)) {
            // Insert user data into the database
            String insertQuery = "INSERT INTO users (name, password, email_id, phone_number) VALUES (?, ?, ?, ?)";
            PreparedStatement preparedStatement = connection.prepareStatement(insertQuery);
            preparedStatement.setString(1, name);
            preparedStatement.setString(2, password);
            preparedStatement.setString(3, email);
            preparedStatement.setString(4, phone);

            int rows = preparedStatement.executeUpdate();
            if (rows > 0) {
                out.println("<h2>Registration Successful!</h2>");
            } else {
                out.println("<h2>Registration Failed. Try again!</h2>");
            }

            // Display all users
            out.println("<h2>Registered Users:</h2>");
            String selectQuery = "SELECT name, email_id, phone_number FROM users";
            Statement statement = connection.createStatement();
            ResultSet resultSet = statement.executeQuery(selectQuery);

            out.println("<table border='1'><tr><th>Name</th><th>Email ID</th><th>Phone Number</th></tr>");
            while (resultSet.next()) {
                out.println("<tr><td>" + resultSet.getString("name") + "</td><td>" +
                        resultSet.getString("email_id") + "</td><td>" +
                        resultSet.getString("phone_number") + "</td></tr>");
            }
            out.println("</table>");

        } catch (SQLException e) {
            e.printStackTrace();
            out.println("<h2>Error: " + e.getMessage() + "</h2>");
        }
    }
}
"""
    with open(os.path.join(exp_dir, "schema.sql"), "w", encoding="utf-8") as f:
        f.write(sql)
    with open(os.path.join(exp_dir, "register.jsp"), "w", encoding="utf-8") as f:
        f.write(register_jsp)
    with open(os.path.join(exp_dir, "RegisterServlet.java"), "w", encoding="utf-8") as f:
        f.write(register_servlet)

def build_all_version_experiments():
    builders = [
        ("exp01_institute_website", build_exp01),
        ("exp02_entry_form", build_exp02),
        ("exp03_responsive_blog", build_exp03),
        ("exp04_input_validation", build_exp04),
        ("exp05_xml_dtd_xsl", build_exp05),
        ("exp06_java_bean", build_exp06),
        ("exp07_node_cli", build_exp07),
        ("exp08_mongodb_aggregation", build_exp08),
        ("exp09_cookie_authentication", build_exp09),
        ("exp10_database_registration", build_exp10)
    ]

    for ver in VERSIONS:
        v_num = ver["num"]
        v_id = ver["id"]
        v_dir = os.path.join(BASE_DIR, v_id, "experiments")
        for folder_name, fn in builders:
            exp_path = os.path.join(v_dir, folder_name)
            os.makedirs(exp_path, exist_ok=True)
            fn(v_num, exp_path)
        print(f"Generated all experiment files for {v_id}")

if __name__ == "__main__":
    build_all_version_experiments()
