# 📚 Combined Classroom Lecture Notes

This folder contains the complete, all-in-one compiled edition of the **21 Handwritten Classroom Lecture Notes** for Aptitude & Reasoning preparation.

## 📄 Primary Combined File

- **File**: [`Complete_Classroom_Notes.pdf`](./Complete_Classroom_Notes.pdf)
- **Total Pages**: 107 Pages
- **Format**: High-resolution scanned handwritten lecture notes with embedded interactive PDF bookmarks (Table of Contents) for every chapter.

---

## 📑 Table of Contents & Page Index

| Chapter | Topic / Subject | Pages | Starting Page | Page Range |
| :---: | :--- | :---: | :---: | :---: |
| **01** | **Number & Alphabetical Quibble** | 7 | Page 1 | 1 – 7 |
| **02** | **Time Sequence Test** | 7 | Page 8 | 8 – 14 |
| **03** | **Direction and Distance & Number Sequences** | 12 | Page 15 | 15 – 26 |
| **04** | **Ranking & Order Test** | 4 | Page 27 | 27 – 30 |
| **05** | **Comparisons & Inequalities** | 2 | Page 31 | 31 – 32 |
| **06** | **Coding and Decoding** | 3 | Page 33 | 33 – 35 |
| **07** | **Arithmetic Reasoning** | 3 | Page 36 | 36 – 38 |
| **08** | **Number Series Patterns** | 3 | Page 39 | 39 – 41 |
| **09** | **Mathematical Operations & Symbols** | 3 | Page 42 | 42 – 44 |
| **10** | **Logical Reasoning Principles** | 1 | Page 45 | 45 |
| **11** | **Analytical Reasoning** | 3 | Page 46 | 46 – 48 |
| **12** | **Quantitative Aptitude Basics** | 4 | Page 49 | 49 – 52 |
| **13** | **Percentage Calculations & Shortcuts** | 5 | Page 53 | 53 – 57 |
| **14** | **Blood Relations & Family Tree Deduction** | 6 | Page 58 | 58 – 63 |
| **15** | **Cubes and Dices Visual Reasoning** | 11 | Page 64 | 64 – 74 |
| **17** | **Profit, Loss & Discount Formulas** | 6 | Page 75 | 75 – 80 |
| **18** | **Data Interpretation (Graphs & Charts)** | 4 | Page 81 | 81 – 84 |
| **19** | **Partnership Business Arithmetic** | 3 | Page 85 | 85 – 87 |
| **20** | **Averages & Mixtures** | 5 | Page 88 | 88 – 92 |
| **21** | **Time and Work Efficiency** | 9 | Page 93 | 93 – 101 |
| **22** | **Time, Speed and Distance (Trains, Boats)** | 6 | Page 102 | 102 – 107 |

---

## 🛠️ How to Re-generate the Combined PDF (The Python / PDF Way)

The combined PDF is generated automatically from the individual chapter files in `../Classroom_Notes/` using the included Python script [`combine_pdfs.py`](./combine_pdfs.py).

### Prerequisites
```bash
pip install pypdf
```

### Run the Merge Script
```bash
python combine_pdfs.py
```

The script will read each chapter PDF, append it in numerical sequence, create PDF bookmarks for navigation, set metadata, and output `Complete_Classroom_Notes.pdf`.
