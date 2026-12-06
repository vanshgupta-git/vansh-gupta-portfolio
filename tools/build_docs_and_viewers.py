import os

BASE_DIR = os.path.abspath("output")

VERSIONS = [
    {
        "id": "version-1-professional-academic",
        "title": "Version 1 — Professional Academic",
        "theme": "academic",
        "desc": "Traditional academic formatting, formal IEEE-style layout, clean code blocks, and university submission ready presentation."
    },
    {
        "id": "version-2-modern-developer",
        "title": "Version 2 — Modern Developer",
        "theme": "modern-dev",
        "desc": "Modern IDE-inspired code formatting, syntax highlighting, dark mode cards, developer-oriented hierarchy, and clean output visualization."
    },
    {
        "id": "version-3-minimal-premium",
        "title": "Version 3 — Minimal & Premium",
        "theme": "minimal",
        "desc": "Swiss minimalist design, pure white background, generous whitespace, elegant typography, and premium technical document layout."
    },
    {
        "id": "version-4-colorful-educational",
        "title": "Version 4 — Colorful Educational",
        "theme": "educational",
        "desc": "Interactive pedagogical tutorial format with color-coded technology stacks, clear explanations, and vibrant visual hierarchy."
    },
    {
        "id": "version-5-creative-technical",
        "title": "Version 5 — Creative Technical",
        "theme": "creative-tech",
        "desc": "Futuristic cyberpunk HUD engineering dossier, neon telemetry accents, dark obsidian panels, and advanced systems-style presentation."
    }
]

MARKDOWN_TEMPLATE = """# RAJ KUMAR GOEL INSTITUTE OF TECHNOLOGY, GHAZIABAD
### Approved by AICTE (Ministry of Education) & PCI (Ministry of Health & FW) GOI, Affiliated to Dr. APJ Abdul Kalam Technical University, Lucknow
**AKTU College Code-033**  
**Accredited by NAAC ('A' Grade), NBA Accredited Programs (B.Tech-ECE, IT) & B.Pharma**

---

## DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING
### Web Technology Lab (BCS 552)

**Design Direction**: {{VERSION_TITLE}}  
*{{VERSION_DESC}}*

| Student Details | Information |
| :--- | :--- |
| **Name** | Dev Srivastav |
| **Roll No.** | 2100330100001 |
| **Section- Batch** | CSE-3A |

---

## INDEX

| S. No. | Experiment Name | Date of Conduction | Date of Submission | Faculty Signature |
| :---: | :--- | :---: | :---: | :---: |
| **1** | Write HTML program for designing your institute website. Display departmental information of your institute on the website. | 15/01/2024 | 22/01/2024 | Verified |
| **2** | Write HTML program to design an entry form for student details/employee information/faculty details. | 29/01/2024 | 05/02/2024 | Verified |
| **3** | Develop a responsive website using CSS and HTML. Website may be for tutorial/blogs/commercial website. | 12/02/2024 | 19/02/2024 | Verified |
| **4** | Write programs using HTML and Java Script for validation of input data. | 26/02/2024 | 04/03/2024 | Verified |
| **5** | Write a program in XML for creation of DTD, which specifies set of rules. Create a style sheet in CSS/ XSL & display the document in internet explorer. | 11/03/2024 | 18/03/2024 | Verified |
| **6** | Create a Java Bean for Employee information (EmpID, Name, Salary, Designation and Department). | 25/03/2024 | 01/04/2024 | Verified |
| **7** | : Build a command-line utility using Node.js that performs a specific task, such as converting text to uppercase, calculating the factorial of a number, or generating random passwords. | 08/04/2024 | 15/04/2024 | Verified |
| **8** | Develop a script that uses MongoDB's aggregation framework to perform operations like grouping, filtering, and sorting. For instance, aggregate user data to find the average age of users in different cities. | 22/04/2024 | 29/04/2024 | Verified |
| **9** | Create a Cookie and add these four user id’s and passwords to this Cookie. Read the user id and passwords entered in the Login form and authenticate with the values available in the cookies. | 06/05/2024 | 13/05/2024 | Verified |
| **10** | : Create a table which should contain at least the following fields: name, password, email-id, phone number. Write Servlet/JSP to connect to that database and extract data from the tables and display them. Insert the details of the users who register with the web site, whenever a new user clicks the submit button in the registration page. | 20/05/2024 | 27/05/2024 | Verified |

---

# EXPERIMENT 01

**Aim**: Write HTML program for designing your institute website. Display departmental information of your institute on the website.

### Index.html
```html
<!DOCTYPE html>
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
</html>
```

### Style.css
```css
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
```

### OUTPUT:
![Experiment 01 Output](images/exp01_output.png)

---

# EXPERIMENT 02

**Aim**: Write HTML program to design an entry form for student details/employee information/faculty details.

### Index.html
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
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
</html>
```

### Style.css
```css
body {
    font-family: Arial, sans-serif;
    background-color: #f4f4f4;
    margin: 0;
    padding: 0;
}

.container {
    max-width: 600px;
    margin: 50px auto;
    padding: 20px;
    background: white;
    box-shadow: 0 0 10px rgba(0,0,0,0.1);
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
select {
    width: 100%;
    padding: 10px;
    margin: 5px 0 15px;
    border: 1px solid #ccc;
    border-radius: 5px;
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
```

### OUTPUT:
![Experiment 02 Output](images/exp02_output.png)

---

# EXPERIMENT 03

**Aim**: Develop a responsive website using CSS and HTML. Website may be for tutorial/blogs/commercial website..

### Index.html
```html
<!DOCTYPE html>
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
</html>
```

### Style.css
```css
* {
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
```

### OUTPUT:
![Experiment 03 Output](images/exp03_output.png)

---

# EXPERIMENT 04

**Aim**: Write programs using HTML and Java Script for validation of input data.

### Index.html
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Input Validation Form</title>
    <link rel="StyleSheet" href="Style.css">
</head>
<body>
    <script src="Script.js"></script>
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
</html>
```

### Style.css
```css
body {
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
}

.error {
    color: red;
    font-size: 0.9em;
    display: none;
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
```

### Javascript:-
```javascript
document.getElementById('registrationForm').addEventListener('submit', function(event) {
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
```

### OUTPUT:
![Experiment 04 Output](images/exp04_output.png)

---

# EXPERIMENT 05

**Aim**: Write a program in XML for creation of DTD, which specifies set of rules. Create a style sheet in CSS/ XSL & display the document in internet explorer.

### Data.xml
```xml
<?xml version="1.0" encoding="UTF-8"?>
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
```

### Library.dtd
```dtd
<!ELEMENT library (book+)>
<!ELEMENT book (title, author, year, genre)>
<!ELEMENT title (#PCDATA)>
<!ELEMENT author (#PCDATA)>
<!ELEMENT year (#PCDATA)>
<!ELEMENT genre (#PCDATA)>
```

### Style.xsl
```xml
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
<xsl:template match="/">
<html>
<head>
    <title>Book Library</title>
    <style>
        body {
            font-family: Arial, sans-serif;
        }
        h1 {
            color: #007BFF;
        }
        .book {
            border: 1px solid #ccc;
            margin: 10px 0;
            padding: 10px;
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
```

### OUTPUT:
![Experiment 05 Output](images/exp05_output.png)

---

# EXPERIMENT 06

**Aim**: Create a Java Bean for Employee information (EmpID, Name, Salary, Designation and Department).

### Step1. Create a Employee.java and EmployeeMain.java class

### Step2. Go to Employee.java and write the code:-
```java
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
                ", name='" + name + '\'' +
                ", salary=" + salary +
                ", designation='" + designation + '\'' +
                ", department='" + department + '\'' +
                '}';
    }
}
```

### Step3. Go to EmployeeMain.java and write the code:-
```java
public class EmployeeMain {
    public static void main(String[] args) {
        Employee employee = new Employee(101, "Dev Srivastav", 80000.0, "Software Engineer", "CSE");
        System.out.println(employee);
    }
}
```

### OUTPUT:
```
run:
Employee{empId=101, name='Dev Srivastav', salary=80000.0, designation='Software Engineer', department='CSE'}
BUILD SUCCESSFUL (total time: 0 seconds)
```
![Experiment 06 Output](images/exp06_output.png)

---

# EXPERIMENT 07

**Aim**: Build a command-line utility using Node.js that performs a specific task, such as converting text to uppercase, calculating the factorial of a number, or generating random passwords.

### Step1. Create file TextToUppercase.js
```javascript
const readline = require('readline');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question("Enter text to convert to uppercase: ", (input) => {
    console.log("Uppercase: ", input.toUpperCase());
    rl.close();
});
```

### Step 2. Create file FactorialCalulating.js
```javascript
const readline = require('readline');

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
    console.log(`The factorial of ${number} is ${factorial(number)}`);
    rl.close();
});
```

**Output:**
```
C:\\Users\\devsr>node FactorialCalculator.js
Enter a number:100
The factorial of 100 is 9.33262154439441e+157
```
![Experiment 07 Factorial Output](images/exp07_factorial_output.png)

### Step 3. Create a file PasswordGenerator.js
```javascript
const crypto = require('crypto');
const readline = require('readline');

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
    console.log(generatePassword(length));
    rl.close();
});
```

**Output:**
```
C:\\Users\\devsr>node PasswordGenerator.js
Enter the desired password length:14
&3U2P=Yltt(a8v

C:\\Users\\devsr>node PasswordGenerator.js
Enter the desired password length:6
ZL0xjR
```
![Experiment 07 Password Output](images/exp07_password_output.png)

---

# Experiment - 08

**Objective**: Develop a script that uses MongoDB's aggregation framework to perform operations like grouping, filtering, and sorting. For instance, aggregate user data to find the average age of users in different cities.

### Prerequisites:
1. Install MongoDB Driver: `npm install mongodb`
2. Have a MongoDB database with a users collection.

### Code:
**aggregate-users.js**:
```javascript
const { MongoClient } = require('mongodb');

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
```

### Output:
```javascript
// MongoDB Document Insertion
> use userDB
< switched to db userDB
> db["users"].insertMany([
    { "name": "Alice", "age": 25, "city": "New York" },
    { "name": "Bob", "age": 30, "city": "Los Angeles" },
    { "name": "Charlie", "age": 35, "city": "New York" },
    { "name": "David", "age": 40, "city": "Chicago" },
    { "name": "Eve", "age": 45, "city": "Los Angeles" }
  ])

// Aggregation Execution in Node.js
PS C:\\Users\\Aditya\\OneDrive\\Desktop\\web_tech_lab\\8_mongo_aggregate> npm install mongodb
up to date, audited 13 packages in 2s
found 0 vulnerabilities

PS C:\\Users\\Aditya\\OneDrive\\Desktop\\web_tech_lab\\8_mongo_aggregate> node aggregate-users.js
Connected to MongoDB
Aggregation Result:
[
  { _id: 'Chicago', averageAge: 40, userCount: 1 },
  { _id: 'Los Angeles', averageAge: 37.5, userCount: 2 },
  { _id: 'New York', averageAge: 30, userCount: 2 }
]
MongoDB connection closed
```
![Experiment 08 Output](images/exp08_mongo_output.png)

---

# Experiment - 09

**Objective**: Assume four users user1, user2, user3 and user4 having the passwords pwd1, pwd2, pwd3 and pwd4 respectively. Write a servlet for doing the following:
1. Create a Cookie and add these four user id’s and passwords to this Cookie.
2. Read the user id and passwords entered in the Login form and authenticate with the values available in the cookies.

### Code:
**LoginServlet.java**:
```java
import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class LoginServlet extends HttpServlet {

    // Handles HTTP GET requests to set cookies for user credentials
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
```

**login.html**:
```html
<!DOCTYPE html>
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
```

### Output:
```
Login Form
User ID: aadi
Password: ••••••••
[Login]

Login Successful! Welcome, aadi.
```
![Experiment 09 Output](images/exp09_login_output.png)

---

# Experiment - 10

**Objective**: Create a table which should contain at least the following fields: name, password, email-id, phone number Write Servlet/JSP to connect to that database and extract data from the tables and display them. Insert the details of the users who register with the web site, whenever a new user clicks the submit button in the registration page.

### Code:

#### 1. Create the Database Table:
```sql
CREATE DATABASE user_database;
USE user_database;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL,
    email_id VARCHAR(100) UNIQUE NOT NULL,
    phone_number VARCHAR(15) NOT NULL
);
```

#### 2. register.jsp:
```jsp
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
```

#### 3. RegisterServlet.java:
```java
import java.io.*;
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
```

### Output:
```
User Registration
Name: [       ]
Password: [       ]
Email ID: [       ]
Phone Number: [       ]
[Register]

Registration Successful!

Registered Users:
+-------+--------------------+--------------+
| Name  | Email ID           | Phone Number |
+-------+--------------------+--------------+
| xyz   | xyz@akgec.ac.in    | 1234567890   |
| pqr   | pqr@akgec.ac.in    | 9876543210   |
+-------+--------------------+--------------+
```
![Experiment 10 Output](images/exp10_db_output.png)
"""

HTML_VIEWER_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{VERSION_TITLE}} — Web Technology Lab (BCS 552)</title>
    <style>
        {{THEME_CSS}}

        body {
            margin: 0;
            padding: 30px 20px;
            background-color: var(--bg-page);
            color: var(--text-main);
            line-height: 1.6;
        }

        .container {
            max-width: 1080px;
            margin: 0 auto;
        }

        .inst-header {
            text-align: center;
            margin-bottom: 35px;
            padding: 25px;
        }

        .inst-header h1 { margin: 0 0 8px; font-size: 26px; }
        .inst-header h3 { margin: 0 0 6px; font-size: 16px; opacity: 0.9; }
        .inst-header p { margin: 4px 0; font-size: 13.5px; opacity: 0.8; }

        .meta-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 15px;
            margin: 25px 0;
        }

        .meta-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            padding: 15px 20px;
            border-radius: 6px;
        }

        .meta-card strong { display: block; font-size: 12px; text-transform: uppercase; color: var(--text-muted); }
        .meta-card span { font-size: 16px; font-weight: 600; }

        .table-wrap {
            overflow-x: auto;
            margin: 30px 0;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 6px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13.5px;
            text-align: left;
        }

        th, td {
            padding: 12px 16px;
            border-bottom: 1px solid var(--border);
        }

        th {
            background: var(--primary-light);
            font-weight: 700;
        }

        .exp-card {
            background: var(--bg-card);
            padding: 30px;
            margin: 40px 0;
        }

        .exp-card h2 {
            margin-top: 0;
            color: var(--primary);
            font-size: 22px;
            border-bottom: 2px solid var(--primary-light);
            padding-bottom: 10px;
        }

        .exp-card h3 {
            margin-top: 24px;
            font-size: 16px;
        }

        pre {
            padding: 16px;
            overflow-x: auto;
            font-size: 13px;
            line-height: 1.5;
        }

        .output-view {
            margin-top: 25px;
            text-align: center;
        }

        .output-view img {
            max-width: 100%;
            border-radius: 6px;
            border: 1px solid var(--border);
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }

        .nav-pills {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
            margin: 20px 0;
            position: sticky;
            top: 10px;
            background: var(--bg-page);
            padding: 10px 0;
            z-index: 100;
        }

        .nav-pills a {
            background: var(--bg-card);
            border: 1px solid var(--border);
            color: var(--text-main);
            padding: 6px 14px;
            text-decoration: none;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            transition: all 0.2s;
        }

        .nav-pills a:hover {
            background: var(--primary);
            color: white;
            border-color: var(--primary);
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Institution Header -->
        <header class="inst-header">
            <h1>RAJ KUMAR GOEL INSTITUTE OF TECHNOLOGY, GHAZIABAD</h1>
            <h3>Approved by AICTE (Ministry of Education) & PCI GOI | Affiliated to Dr. APJ AKTU, Lucknow</h3>
            <p><strong>AKTU College Code: 033</strong> | Accredited by NAAC ('A' Grade) | NBA Accredited Programs</p>
            <h2 style="margin: 15px 0 5px; color: var(--primary);">DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING</h2>
            <h3>Web Technology Lab (BCS 552) — {{VERSION_TITLE}}</h3>
        </header>

        <!-- Student Meta Cards -->
        <div class="meta-grid">
            <div class="meta-card">
                <strong>Student Name</strong>
                <span>Dev Srivastav</span>
            </div>
            <div class="meta-card">
                <strong>Roll Number</strong>
                <span>2100330100001</span>
            </div>
            <div class="meta-card">
                <strong>Section - Batch</strong>
                <span>CSE-3A</span>
            </div>
            <div class="meta-card">
                <strong>Academic Year</strong>
                <span>2024 - 2025</span>
            </div>
        </div>

        <!-- Jump Navigation -->
        <nav class="nav-pills">
            <a href="#exp1">Exp 1</a>
            <a href="#exp2">Exp 2</a>
            <a href="#exp3">Exp 3</a>
            <a href="#exp4">Exp 4</a>
            <a href="#exp5">Exp 5</a>
            <a href="#exp6">Exp 6</a>
            <a href="#exp7">Exp 7</a>
            <a href="#exp8">Exp 8</a>
            <a href="#exp9">Exp 9</a>
            <a href="#exp10">Exp 10</a>
        </nav>

        <!-- Index Table -->
        <div class="table-wrap">
            <table>
                <thead>
                    <tr>
                        <th style="width: 50px;">S.No</th>
                        <th>Experiment Title</th>
                        <th style="width: 130px;">Conduction</th>
                        <th style="width: 130px;">Submission</th>
                        <th style="width: 100px;">Faculty Sign</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>1</td>
                        <td>Write HTML program for designing your institute website. Display departmental information of your institute on the website.</td>
                        <td>15/01/2024</td>
                        <td>22/01/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>2</td>
                        <td>Write HTML program to design an entry form for student details/employee information/faculty details.</td>
                        <td>29/01/2024</td>
                        <td>05/02/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>3</td>
                        <td>Develop a responsive website using CSS and HTML. Website may be for tutorial/blogs/commercial website.</td>
                        <td>12/02/2024</td>
                        <td>19/02/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>4</td>
                        <td>Write programs using HTML and Java Script for validation of input data.</td>
                        <td>26/02/2024</td>
                        <td>04/03/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>5</td>
                        <td>Write a program in XML for creation of DTD, which specifies set of rules. Create a style sheet in CSS/ XSL & display the document in internet explorer.</td>
                        <td>11/03/2024</td>
                        <td>18/03/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>6</td>
                        <td>Create a Java Bean for Employee information (EmpID, Name, Salary, Designation and Department).</td>
                        <td>25/03/2024</td>
                        <td>01/04/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>7</td>
                        <td>: Build a command-line utility using Node.js that performs a specific task, such as converting text to uppercase, calculating the factorial of a number, or generating random passwords.</td>
                        <td>08/04/2024</td>
                        <td>15/04/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>8</td>
                        <td>Develop a script that uses MongoDB's aggregation framework to perform operations like grouping, filtering, and sorting. For instance, aggregate user data to find the average age of users in different cities.</td>
                        <td>22/04/2024</td>
                        <td>29/04/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>9</td>
                        <td>Create a Cookie and add these four user id’s and passwords to this Cookie. Read the user id and passwords entered in the Login form and authenticate with the values available in the cookies.</td>
                        <td>06/05/2024</td>
                        <td>13/05/2024</td>
                        <td>Verified</td>
                    </tr>
                    <tr>
                        <td>10</td>
                        <td>: Create a table which should contain at least the following fields: name, password, email-id, phone number. Write Servlet/JSP to connect to that database and extract data from the tables and display them. Insert the details of the users who register with the web site, whenever a new user clicks the submit button in the registration page.</td>
                        <td>20/05/2024</td>
                        <td>27/05/2024</td>
                        <td>Verified</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- EXPERIMENT 01 -->
        <article class="exp-card" id="exp1">
            <h2>EXPERIMENT 01</h2>
            <p><strong>Aim:</strong> Write HTML program for designing your institute website. Display departmental information of your institute on the website.</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp01_output.png" alt="Experiment 1 Output">
            </div>
        </article>

        <!-- EXPERIMENT 02 -->
        <article class="exp-card" id="exp2">
            <h2>EXPERIMENT 02</h2>
            <p><strong>Aim:</strong> Write HTML program to design an entry form for student details/employee information/faculty details.</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp02_output.png" alt="Experiment 2 Output">
            </div>
        </article>

        <!-- EXPERIMENT 03 -->
        <article class="exp-card" id="exp3">
            <h2>EXPERIMENT 03</h2>
            <p><strong>Aim:</strong> Develop a responsive website using CSS and HTML. Website may be for tutorial/blogs/commercial website..</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp03_output.png" alt="Experiment 3 Output">
            </div>
        </article>

        <!-- EXPERIMENT 04 -->
        <article class="exp-card" id="exp4">
            <h2>EXPERIMENT 04</h2>
            <p><strong>Aim:</strong> Write programs using HTML and Java Script for validation of input data.</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp04_output.png" alt="Experiment 4 Output">
            </div>
        </article>

        <!-- EXPERIMENT 05 -->
        <article class="exp-card" id="exp5">
            <h2>EXPERIMENT 05</h2>
            <p><strong>Aim:</strong> Write a program in XML for creation of DTD, which specifies set of rules. Create a style sheet in CSS/ XSL & display the document in internet explorer.</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp05_output.png" alt="Experiment 5 Output">
            </div>
        </article>

        <!-- EXPERIMENT 06 -->
        <article class="exp-card" id="exp6">
            <h2>EXPERIMENT 06</h2>
            <p><strong>Aim:</strong> Create a Java Bean for Employee information (EmpID, Name, Salary, Designation and Department).</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp06_output.png" alt="Experiment 6 Output">
            </div>
        </article>

        <!-- EXPERIMENT 07 -->
        <article class="exp-card" id="exp7">
            <h2>EXPERIMENT 07</h2>
            <p><strong>Aim:</strong> Build a command-line utility using Node.js that performs a specific task, such as converting text to uppercase, calculating the factorial of a number, or generating random passwords.</p>
            <div class="output-view">
                <h3>Factorial CLI Output:</h3>
                <img src="images/exp07_factorial_output.png" alt="Experiment 7 Factorial Output">
                <h3>Password Generator CLI Output:</h3>
                <img src="images/exp07_password_output.png" alt="Experiment 7 Password Output">
            </div>
        </article>

        <!-- EXPERIMENT 08 -->
        <article class="exp-card" id="exp8">
            <h2>Experiment - 08</h2>
            <p><strong>Objective:</strong> Develop a script that uses MongoDB's aggregation framework to perform operations like grouping, filtering, and sorting. For instance, aggregate user data to find the average age of users in different cities.</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp08_mongo_output.png" alt="Experiment 8 Output">
            </div>
        </article>

        <!-- EXPERIMENT 09 -->
        <article class="exp-card" id="exp9">
            <h2>Experiment - 09</h2>
            <p><strong>Objective:</strong> Assume four users user1, user2, user3 and user4 having the passwords pwd1, pwd2, pwd3 and pwd4 respectively. Write a servlet for doing the following: 1. Create a Cookie and add these four user id’s and passwords to this Cookie. 2. Read the user id and passwords entered in the Login form and authenticate with the values available in the cookies.</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp09_login_output.png" alt="Experiment 9 Output">
            </div>
        </article>

        <!-- EXPERIMENT 10 -->
        <article class="exp-card" id="exp10">
            <h2>Experiment - 10</h2>
            <p><strong>Objective:</strong> Create a table which should contain at least the following fields: name, password, email-id, phone number Write Servlet/JSP to connect to that database and extract data from the tables and display them. Insert the details of the users who register with the web site, whenever a new user clicks the submit button in the registration page.</p>
            <div class="output-view">
                <h3>Output Preview:</h3>
                <img src="images/exp10_db_output.png" alt="Experiment 10 Output">
            </div>
        </article>
    </div>
</body>
</html>"""

def get_theme_css(theme):
    if theme == "academic":
        return """
        :root {
            --bg-page: #f8fafc;
            --bg-card: #ffffff;
            --text-main: #0f172a;
            --text-muted: #475569;
            --primary: #003366;
            --primary-light: #e0f2fe;
            --border: #cbd5e1;
            --font-main: 'Times New Roman', Times, Georgia, serif;
            --font-code: 'Courier New', Courier, monospace;
        }
        body { font-family: var(--font-main); }
        .inst-header { border-bottom: 3px double var(--primary); padding-bottom: 20px; }
        .exp-card { border: 1px solid var(--border); box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); }
        pre { background: #f1f5f9; border: 1px solid #cbd5e1; color: #0f172a; font-family: var(--font-code); }
        """
    elif theme == "modern-dev":
        return """
        :root {
            --bg-page: #0d1117;
            --bg-card: #161b22;
            --text-main: #e6edf3;
            --text-muted: #8b949e;
            --primary: #58a6ff;
            --primary-light: rgba(56, 189, 248, 0.1);
            --border: #30363d;
            --font-main: system-ui, -apple-system, sans-serif;
            --font-code: 'JetBrains Mono', 'Fira Code', monospace;
        }
        body { font-family: var(--font-main); }
        .inst-header { border-bottom: 1px solid var(--border); }
        .exp-card { border: 1px solid var(--border); background: var(--bg-card); box-shadow: 0 10px 30px rgba(0,0,0,0.5); border-radius: 10px; }
        pre { background: #0b0f14; border: 1px solid #30363d; color: #58a6ff; font-family: var(--font-code); border-radius: 8px; }
        """
    elif theme == "minimal":
        return """
        :root {
            --bg-page: #ffffff;
            --bg-card: #ffffff;
            --text-main: #111827;
            --text-muted: #6b7280;
            --primary: #111827;
            --primary-light: #f3f4f6;
            --border: #e5e7eb;
            --font-main: -apple-system, BlinkMacSystemFont, 'Inter', 'Helvetica Neue', sans-serif;
            --font-code: 'SF Mono', Menlo, Consolas, monospace;
        }
        body { font-family: var(--font-main); }
        .inst-header { border-bottom: 1px solid var(--border); }
        .exp-card { border: 1px solid var(--border); box-shadow: 0 1px 3px rgba(0,0,0,0.04); }
        pre { background: #fafafa; border: 1px solid #eaeaea; color: #111827; font-family: var(--font-code); }
        """
    elif theme == "educational":
        return """
        :root {
            --bg-page: #eef2ff;
            --bg-card: #ffffff;
            --text-main: #1e1b4b;
            --text-muted: #4338ca;
            --primary: #4f46e5;
            --primary-light: #e0e7ff;
            --border: #c7d2fe;
            --font-main: 'Segoe UI', system-ui, sans-serif;
            --font-code: 'Cascadia Code', Consolas, monospace;
        }
        body { font-family: var(--font-main); }
        .inst-header { background: linear-gradient(135deg, #4f46e5, #7c3aed); color: white; border-radius: 16px; padding: 30px; box-shadow: 0 10px 25px rgba(79, 70, 229, 0.2); }
        .exp-card { border: 2px solid var(--border); border-radius: 16px; box-shadow: 0 10px 20px rgba(0,0,0,0.05); }
        pre { background: #f8fafc; border: 2px solid #e2e8f0; color: #312e81; font-family: var(--font-code); border-radius: 12px; }
        """
    else: # creative-tech
        return """
        :root {
            --bg-page: #060913;
            --bg-card: #0b0f1d;
            --text-main: #c8d3f5;
            --text-muted: #828bb8;
            --primary: #00f0ff;
            --primary-light: rgba(0, 240, 255, 0.12);
            --border: rgba(0, 240, 255, 0.3);
            --font-main: 'Space Grotesk', system-ui, sans-serif;
            --font-code: 'Fira Code', monospace;
        }
        body { font-family: var(--font-main); }
        .inst-header { border: 1px solid var(--primary); box-shadow: 0 0 30px rgba(0, 240, 255, 0.15); background: #0c1222; border-radius: 8px; }
        .exp-card { border: 1px solid var(--border); box-shadow: 0 0 20px rgba(0, 240, 255, 0.1); border-radius: 6px; }
        pre { background: #05070e; border: 1px solid rgba(0, 240, 255, 0.25); color: #00f0ff; font-family: var(--font-code); border-radius: 6px; }
        """

def build_all():
    for ver in VERSIONS:
        v_id = ver["id"]
        v_title = ver["title"]
        v_desc = ver["desc"]
        theme = ver["theme"]
        v_dir = os.path.join(BASE_DIR, v_id)

        # 1. Write README.md
        md = MARKDOWN_TEMPLATE.replace("{{VERSION_TITLE}}", v_title).replace("{{VERSION_DESC}}", v_desc)
        with open(os.path.join(v_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(md)

        # 2. Write index.html
        theme_css = get_theme_css(theme)
        html = HTML_VIEWER_TEMPLATE.replace("{{VERSION_TITLE}}", v_title).replace("{{THEME_CSS}}", theme_css)
        with open(os.path.join(v_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)

        print(f"Successfully generated README.md and index.html for {v_id}")

if __name__ == "__main__":
    build_all()
