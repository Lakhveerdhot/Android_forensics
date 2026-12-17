# Android Forensics Tool

This is an open-source Android forensics project designed to collect device information, organize investigation cases, and generate forensic reports.

## Features

- Android device information collection.
- ADB-based device communication.
- Forensic data collection from supported Android devices.
- Separate directories for investigation cases.
- Database collection and conversion.
- Report generation.

## Requirements

- Python 3
- Android Debug Bridge (ADB)
- USB debugging enabled on the Android device.
- Required Python dependencies.

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/Lakhveerdhot/Android_forensics.git
cd Android_forensics
```

**2. Create and activate a virtual environment (recommended)**

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure ADB**

Install Android Platform Tools and make sure `adb` is accessible from your terminal.

Check the connection:

```bash
adb devices
```

## Usage

Connect your Android test device using USB and enable USB debugging.

Run the collector:

```bash
python collector.py --option all --session_name CaseNo1 --tags tag1,tag2
```

Collected information and reports are stored in the project's data directory, organized by case/session.

**Note:** The data accessible to the collector depends on the device permissions and Android security restrictions. Some extraction features require root access.

## Database Conversion

Use `converter.py` to convert supported database files into readable formats.

Example:

```bash
python converter.py input.db output/ json
```

Supported output formats include JSON and TSV, depending on the converter implementation.

## Project Structure

```text
OpenMF/
│
├── collector.py
├── converter.py
├── scripts/
├── flask-backend/
├── React-frontend/
├── requirements.txt
├── README.md
└── .gitignore
```

## Security and Privacy

- Use this tool only on devices you own or have explicit authorization to investigate.
- Do not upload personal device data, forensic evidence, or sensitive information to public repositories.
- Review scripts carefully before running them with elevated permissions.
- Test extraction features using authorized test devices or emulators.

## Contributing

Contributions, bug reports, and suggestions are welcome. Please review the existing code and test your changes before submitting a pull request.

## License

Refer to the original project's license and repository terms before redistributing or modifying this project.

---

**Project:** Android Forensics Tool  
**Repository:** https://github.com/Lakhveerdhot/Android_forensics