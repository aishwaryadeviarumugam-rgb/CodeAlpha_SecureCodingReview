# Secure Coding Review

## CodeAlpha Cyber Security Internship — Task 3

### 1. Project Overview

This project performs a security review of a simple Python login application.

The initial application was intentionally created with common security weaknesses. The purpose of the review is to identify these vulnerabilities, explain their risks, and recommend secure coding practices to improve the application.

**Programming Language:** Python

**Application:** Login Authentication System

---

## 2. Objective

The objectives of this security review are:

* Identify security vulnerabilities in the application.
* Understand the risks associated with insecure coding practices.
* Recommend appropriate security improvements.
* Develop a more secure version of the application.
* Compare the vulnerable and improved implementations.

---

## 3. Security Findings

### Finding 1 — Hardcoded Credentials

**Severity:** High

**Issue:**

The username and password are directly stored in the source code:

```python
USERNAME = "admin"
PASSWORD = "admin123"
```

**Risk:**

Anyone who can access the source code can obtain the login credentials.

**Recommendation:**

Credentials should not be stored directly in source code. In a real application, authentication data should be stored securely using appropriate configuration and credential-management mechanisms.

---

### Finding 2 — Weak Password

**Severity:** High

**Issue:**

The application uses:

```text
admin123
```

as the password.

**Risk:**

Simple and predictable passwords are easier to guess or compromise.

**Recommendation:**

Use strong passwords with a combination of uppercase and lowercase letters, numbers, and special characters. Applications should also enforce appropriate password policies.

---

### Finding 3 — Plain-Text Password Handling

**Severity:** High

**Issue:**

The application directly compares the password entered by the user with a password stored as plain text.

**Risk:**

If the stored credential data is exposed, the actual password is immediately revealed.

**Recommendation:**

Passwords should be securely hashed using a password-hashing algorithm designed for credential storage. Passwords should not be stored as plain text.

---

### Finding 4 — Unlimited Login Attempts

**Severity:** Medium

**Issue:**

The application allows users to repeatedly attempt to log in without any restriction.

**Risk:**

An attacker could repeatedly try passwords, increasing the possibility of a successful password-guessing attack.

**Recommendation:**

Implement controls such as login attempt limits, temporary account lockouts, or appropriate rate limiting.

---

### Finding 5 — No Secure Authentication Mechanism

**Severity:** High

**Issue:**

The application uses a basic username and password comparison without additional authentication security controls.

**Risk:**

The authentication mechanism provides limited protection against common attacks.

**Recommendation:**

Use secure authentication practices, password hashing, controlled login attempts, and secure credential management.

---

## 4. Risk Summary

| Finding                       | Severity | Recommended Action                        |
| ----------------------------- | -------- | ----------------------------------------- |
| Hardcoded credentials         | High     | Remove credentials from source code       |
| Weak password                 | High     | Enforce strong password policies          |
| Plain-text password handling  | High     | Use secure password hashing               |
| Unlimited login attempts      | Medium   | Add attempt limits/rate limiting          |
| Weak authentication mechanism | High     | Implement secure authentication practices |

---

## 5. Recommended Secure Coding Practices

The following practices should be followed:

1. Never hardcode passwords in source code.
2. Never store passwords as plain text.
3. Use secure password hashing.
4. Use strong password policies.
5. Limit repeated authentication attempts.
6. Keep sensitive configuration separate from application source code.
7. Regularly review source code for security vulnerabilities.
8. Use security testing and static-analysis tools where appropriate.

---

## 6. Conclusion

The security review identified several weaknesses in the original login application, including hardcoded credentials, weak password handling, and unlimited login attempts.

The findings demonstrate how insecure coding practices can weaken an authentication system. The next stage of this project is to implement a more secure version of the application and compare it with the original implementation.

This review helped demonstrate the importance of secure coding practices during software development.

## 7. Remediation Results

After identifying the vulnerabilities in the original application, security improvements were implemented in `secure_app.py`.

### Before and After Comparison

| Security Issue                | Vulnerable Application                  | Secure Application                |
| ----------------------------- | --------------------------------------- | --------------------------------- |
| Hardcoded plain-text password | Password stored directly in source code | Password represented using a hash |
| Password visibility           | Password entered using normal input     | Password hidden using `getpass`   |
| Login attempts                | Unlimited attempts                      | Maximum of 3 attempts             |
| Failed login handling         | Basic error message                     | Remaining attempts displayed      |
| Password storage              | Plain-text comparison                   | Hashed password comparison        |

### Testing Results

The secure application was tested using both valid and invalid credentials.

#### Valid Login Test

A valid username and password were provided.

**Result:** Login successful.

#### Invalid Login Test

An incorrect password was entered repeatedly.

**Result:**

```text
Invalid username or password. Attempts remaining: 2
Invalid username or password. Attempts remaining: 1
Too many failed attempts. Access denied.
```

The test demonstrates that the improved application limits repeated authentication attempts.

### Security Improvements

The following improvements were implemented:

* Password input is hidden from the terminal.
* Password verification uses a hash instead of direct plain-text comparison.
* Login attempts are limited to three.
* Failed authentication attempts are handled safely.
* The application provides a generic invalid-credential message.

### Conclusion

The secure version demonstrates how common authentication weaknesses can be addressed through secure coding practices. Comparing the vulnerable and secure versions shows the importance of protecting credentials, controlling authentication attempts, and avoiding plain-text password handling.
