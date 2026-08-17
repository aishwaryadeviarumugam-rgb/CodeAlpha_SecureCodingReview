# Secure Coding Review

## CodeAlpha Cyber Security Internship — Task 3

### 📌 Project Overview

This project demonstrates a secure coding review of a simple Python login application.

The original application was intentionally created with common security weaknesses. A security review was performed to identify the vulnerabilities, assess their risks, and recommend appropriate security improvements.

A secure version of the application was then developed to demonstrate the remediation of the identified issues.

---

## 🎯 Objective

The objectives of this project are:

* Review source code for security vulnerabilities.
* Identify insecure coding practices.
* Explain the risks associated with the vulnerabilities.
* Recommend secure coding practices.
* Implement security improvements.
* Compare the vulnerable and secure versions.

---

## 🛠️ Technologies Used

* Python 3.14.3
* Visual Studio Code
* Git & GitHub
* Python `hashlib`
* Python `getpass`

---

## 📂 Project Structure

```text
CodeAlpha_SecureCodingReview/
│
├── vulnerable_app.py
├── secure_app.py
├── security_report.md
└── README.md
```

---

## 🔴 Vulnerable Application

The original application contains several security weaknesses.

### Identified Vulnerabilities

1. Hardcoded credentials
2. Weak password
3. Plain-text password handling
4. Unlimited login attempts
5. Lack of secure authentication controls

The vulnerable application is included in `vulnerable_app.py` for demonstration and comparison purposes.

---

## 🟢 Secure Application

The improved application is available in:

```text
secure_app.py
```

The following security improvements were implemented:

* Password verification using hashing
* Hidden password input
* Maximum of three login attempts
* Improved failed-login handling
* Generic invalid-credential messages

---

## ▶️ How to Run

### Run the Vulnerable Application

Open the terminal in the project directory and run:

```bash
py vulnerable_app.py
```

The application demonstrates the original insecure authentication behavior.

### Run the Secure Application

Run:

```bash
py secure_app.py
```

The secure application will request a username and password.

For the demonstration version, the valid credentials are:

```text
Username: admin
Password: CodeAlpha@2026
```

The password is hidden while being entered.

---

## 🧪 Security Testing

The secure application was tested using both valid and invalid credentials.

### Successful Login

A valid username and password result in:

```text
Login successful!
```

### Failed Login

Repeated incorrect passwords result in:

```text
Invalid username or password. Attempts remaining: 2
Invalid username or password. Attempts remaining: 1
Too many failed attempts. Access denied.
```

This demonstrates the three-attempt login protection.

---

## 📊 Vulnerability Summary

| Vulnerability                | Severity | Remediation                           |
| ---------------------------- | -------- | ------------------------------------- |
| Hardcoded credentials        | High     | Remove credentials from source code   |
| Weak password                | High     | Use stronger password policies        |
| Plain-text password handling | High     | Use password hashing                  |
| Unlimited login attempts     | Medium   | Limit authentication attempts         |
| Weak authentication controls | High     | Apply secure authentication practices |

---

## 📄 Security Report

A detailed security assessment is available in:

```text
security_report.md
```

The report contains:

* Security findings
* Severity levels
* Risks
* Recommended remediation
* Before-and-after comparison
* Testing results
* Security improvements

---

## 🔐 Ethical and Security Note

This project is intended for educational and authorized security-review purposes.

The vulnerable code is intentionally insecure and should not be used in a production environment.

Real applications should use established authentication frameworks and properly managed credential storage rather than relying on this demonstration code.

---

## 📚 Learning Outcomes

Through this project, I learned:

* How to perform a basic secure code review.
* How to identify common authentication vulnerabilities.
* Why hardcoded credentials are unsafe.
* The importance of password hashing.
* How login-attempt controls improve security.
* How to document vulnerabilities and remediation.
* How secure coding practices can reduce application security risks.

---

## 👩‍💻 Author

**Aishwarya Devi A L**

**CodeAlpha Cyber Security Internship**

**Task 3 — Secure Coding Review**
