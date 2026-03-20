# Password Analyzer & Wordlist Generator

A Python-based desktop application with a graphical user interface (GUI) that allows you to analyze password strength and generate highly customized wordlists for security testing.

## Features

- **Password Strength Analyzer**:
  - Leverages the powerful `zxcvbn` library to accurately estimate password entropy and crack times.
  - Provides a score (0 to 4) and human-readable crack time estimates.
  - Offers actionable feedback and suggestions to improve password strength.

- **Custom Wordlist Generator**:
  - Generates extensive, target-specific wordlists based on a target's Name, Important Date, and Pet Name.
  - Automatically incorporates:
    - Leetspeak substitutions (e.g., 'a' -> '@', 'e' -> '3')
    - Common year combinations (1990 - 2030)
    - Common punctuation patterns (`!`, `@`, `#`, `$`, `123`)
  - Uses `nltk` for synonym handling and advanced permutations using Python's `itertools`.
  - Exports the final generated list to a `.txt` file using a standard file save dialog.

## Requirements

- Python 3.9+
- `zxcvbn`: For password strength estimation.
- `nltk`: For word processing and synonym generation.
- `tkinter`: Standard Python GUI library (usually included with Python installations).

## Installation

1. Clone or download the repository (or navigate to your working directory):
   ```bash
   git clone <repository_url>
   cd PasswordAnalyzer
   ```

2. Install the required external Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

*(Note: The `nltk` library will automatically download the required `wordnet` corpus in the background on its first run.)*

## Usage

Simply run the main application script from your terminal:

```bash
python main.py
```

A graphical Window will open with two tabs:

1. **Password Analyzer**: Type the password you wish to test, optionally toggle visibility, and click "Analyze" to see a comprehensive report.
2. **Wordlist Generator**: Fill in the `Name`, `Important Date`, and/or `Pet Name` fields. Click "Generate Wordlist" and choose where to save your output `.txt` file.

## Legal Disclaimer

This tool is strictly intended for educational purposes, security research, and authorized auditing only. **Any other usage is strictly prohibited.** Under no circumstances should the custom wordlists be used to attempt unauthorized access to systems or accounts you do not own or have explicit permission to test.
