# README Generator

Step8Up Week-6 Asignment. A command-line tool to generate readme files from your answers.

## Description

It walks you through a set of questions —
project title, description, installation steps, usage info,
license, author, and contact details — and generates a md file.

## Installation

Clone the repository and set up a virtual environment:

```bash
git clone https://github.com/deedaryani/CMD-Line_Readme-Generator
cd CMD-Line_Readme-Generator

# Create and activate a virtual environment
python -m venv venv / python3 -m venv venv
venv\Scripts\activate / source venv/bin/activate   

# Install dependencies
pip install -r requirements.txt
```

## Usage

With your virtual environment activated, run:

```bash
python main.py
```

You'll be asked:

1. **Project Title**
2. **Description**
3. **Installation Instructions** 
4. **Usage Information** 
5. **License** (choose from a dropdown list)
6. **Author Name**
7. **Contact Information**

An `output.md` file is then written to the current directory.

## Project Structure

```
CMD-Line_Readme-Generator
├── main.py                       # Entry point
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── readme_generator/
    ├── project.py                # Project data
    ├── questions.py              # PyInquirer classes
    └── generator.py              # Builds and writes the md file
```

## License
 
MIT

## Author

Dee
