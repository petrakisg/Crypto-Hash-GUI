# File Integrity Verification with Hash Functions (GUI)

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-yellow.svg)
![Cryptography](https://img.shields.io/badge/Security-Cryptography-red.svg)

> **Academic Context**: This project was developed as an assignment for the **"Information Security Systems"** course (6th Semester, Spring 2025) at the Department of Informatics and Telecommunications (Dit-Uoi), University of Ioannina.

This repository contains a graphical user interface (GUI) application written in Python for computing and verifying file integrity using cryptographic hash functions, ensuring defense against file tampering.

---

## 📖 About the Project

In the domain of Information Security, verifying the integrity of files is a critical operation. This project implements a complete file hashing and verification pipeline with the following features:

- **Multi-Algorithm Support**: Compute hashes using MD5, SHA-1, SHA-256, and SHA3-256.
- **Graphical Interface**: A user-friendly `tkinter` GUI that allows file browsing, algorithm selection, and one-click hash computation or verification.
- **Timing Attack Mitigation**: The verification module uses `hmac.compare_digest()` for constant-time comparison, preventing side-channel timing attacks.
- **Modular Architecture**: The codebase is split into three logical modules (hashing core, integrity verification, CLI interface) plus a unified GUI frontend.

---

## 📂 Repository Structure

```text
Crypto-Hash-GUI/
├── GUI_OPTIMAL.py                              # Main Tkinter GUI application
├── Ask12814.py                                 # Core hashing & secure comparison functions
├── Ask22814.py                                 # Integrity verification module
└── Ask32814.py                                 # CLI interface for terminal-based usage
```

## 📄 File Descriptions

| File | Description |
| :--- | :--- |
| **`GUI_OPTIMAL.py`** | The final, optimized Graphical User Interface developed with `tkinter`. It allows users to select a file (Browse), choose a hashing algorithm (MD5, SHA-1, SHA-256, SHA3-256), and Compute or Verify its hash against an expected value safely (mitigating timing attacks via `hmac.compare_digest`). |
| **`Ask12814.py`** | Core module implementing `calculate_file_hash()` (streaming 64KB block reads for memory efficiency) and `secure_hash_compare()` (constant-time comparison). |
| **`Ask22814.py`** | Integrity verification module. Provides `verify_file_integrity()` which combines hash computation with secure comparison against an expected value. |
| **`Ask32814.py`** | Standalone CLI interface allowing terminal-based hash computation and file integrity verification via an interactive menu. |

---

## ⚙️ Setup & Execution

1. Ensure you have **Python 3.x** installed. The required libraries (`hashlib`, `tkinter`, `hmac`) are part of the Python Standard Library, so *no external packages need to be installed* via `pip`.
2. To launch the graphical interface, open a terminal in the repository folder and run:
   ```bash
   python GUI_OPTIMAL.py
   ```
3. From the application window, browse for a file, select a hashing algorithm (e.g., `SHA-256`), and click "Compute". To verify a file, paste the expected hash in the input field and click "Verify".
4. Alternatively, for terminal-based usage:
   ```bash
   python Ask32814.py
   ```

---

## 👨‍💻 Author

This project was developed at the **Department of Informatics and Telecommunications, University of Ioannina (Arta, Greece)**.

- **George Petrakis** (petrakisgeorge@icloud.com)

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).

*University of Ioannina - Department of Informatics and Telecommunications (Arta, Greece)*
