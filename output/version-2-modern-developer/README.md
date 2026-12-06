# RAJ KUMAR GOEL INSTITUTE OF TECHNOLOGY, GHAZIABAD
### Approved by AICTE (Ministry of Education) & PCI (Ministry of Health & FW) GOI, Affiliated to Dr. APJ Abdul Kalam Technical University, Lucknow
**AKTU College Code-033**  
**Accredited by NAAC ('A' Grade), NBA Accredited Programs (B.Tech-ECE, IT) & B.Pharma**

---

## DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING
### Web Technology Lab (BCS 552)

**Design Direction**: Version 2 — Modern Developer  
*Modern IDE-inspired code formatting, syntax highlighting, dark mode cards, developer-oriented hierarchy, and clean output visualization.*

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
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailPattern.test(email)) {
        document.getElementById('emailError').style.display = 'block';
        valid = false;
    }

    // Validate Phone Number
    const phone = document.getElementById('phone').value;
    const phonePattern = /^\d{10}$/; // Adjust regex based on your requirement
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
                ", name='" + name + ''' +
                ", salary=" + salary +
                ", designation='" + designation + ''' +
                ", department='" + department + ''' +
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
C:\Users\devsr>node FactorialCalculator.js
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
C:\Users\devsr>node PasswordGenerator.js
Enter the desired password length:14
&3U2P=Yltt(a8v

C:\Users\devsr>node PasswordGenerator.js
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
PS C:\Users\Aditya\OneDrive\Desktop\web_tech_lab\8_mongo_aggregate> npm install mongodb
up to date, audited 13 packages in 2s
found 0 vulnerabilities

PS C:\Users\Aditya\OneDrive\Desktop\web_tech_lab\8_mongo_aggregate> node aggregate-users.js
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
