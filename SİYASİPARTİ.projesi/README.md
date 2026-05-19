# Political Party and Election Management System

This project was developed as part of an Object-Oriented Programming (OOP) course assignment.

The project is a console-based political party and election management system designed for Kyrgyzstan. It allows citizens from different regions to vote for political parties and candidates while managing voter and election information using file-based systems.

The main purpose of this project was to improve my Object-Oriented Programming, modular programming, and file handling skills using Python.

---

## Features

### Voter Features
- Voter registration system
- Secure login with ID and password
- View personal voter information
- Update or delete voter information
- Submit complaints and feedback
- Vote only once

### Political Party Features
- Display political party information
- View party programs
- View candidate lists
- Candidate detail system

### Election System Features
- Automatic vote counting
- Election result reports
- Regional vote statistics
- Candidate-based and party-based analysis
- Pie chart visualization using Matplotlib

---

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- File Handling
- Rich Library
- Matplotlib

---

## Project Structure

```bash
SİYASİPARTİ_projesi/
│
├── src/
│   │
│   ├── aday_ve_parti_paneli/
│   │   ├── __init__.py
│   │   ├── aday_ve_parti_bilgileri.py
│   │   └── bilgileri_duzenleme.py
│   │
│   ├── oy_kullanma_paneli/
│   │   ├── __init__.py
│   │   ├── kayit_olma.py
│   │   ├── oy_verme.py
│   │   └── oy_sayma.py
│   │
│   ├── secmen_paneli/
│   │   ├── __init__.py
│   │   └── secmen_bilgileri.py
│   │
│   ├── main.py
│   └── menu.py
│
├── txt_dosyalar/
│   ├── aday_sifresi.txt
│   ├── adaylar.txt
│   ├── oylar.txt
│   ├── parti_program.txt
│   ├── partiler.txt
│   ├── secmenler.txt
│   └── sikayetler.txt



Author: Erbol Zhanyshov
HİTİT:  Computer Engineering Student