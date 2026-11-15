"""
Combine 21 Classroom Notes PDFs into a single unified PDF with interactive bookmarks.
"""

import os
from pypdf import PdfWriter

CHAPTERS = [
    ("01", "Number & Alphabetical Quibble", "Chap 01 NUMBER.pdf"),
    ("02", "Time Sequence Test", "Chap 02 Time Sequence.pdf"),
    ("03", "Direction and Distance & Number Sequences", "Chap 03 Direction and Distance.pdf"),
    ("04", "Ranking & Order Test", "Chap 04 Ranking.pdf"),
    ("05", "Comparisons & Inequalities", "CHap 05 COmparison.pdf"),
    ("06", "Coding and Decoding", "Chap06 Coding and decoding.pdf"),
    ("07", "Arithmetic Reasoning", "chap 07 Arithmetic reasoning.pdf"),
    ("08", "Number Series Patterns", "Chap 08 NUmber series.pdf"),
    ("09", "Mathematical Operations & Symbols", "Chap 09 Maths Operation.pdf"),
    ("10", "Logical Reasoning Principles", "Chap 10 Logical Reasoning.pdf"),
    ("11", "Analytical Reasoning", "Chap 11 Analytical Reasoning.pdf"),
    ("12", "Quantitative Aptitude Basics", "Chap 12 Quantitaive Aptitude.pdf"),
    ("13", "Percentage Calculations & Shortcuts", "Chap 13 Percentage.pdf"),
    ("14", "Blood Relations & Family Tree Deduction", "Chap 14 Blood relation.pdf"),
    ("15", "Cubes and Dices Visual Reasoning", "Chap15 Cubes abd dices.pdf"),
    ("17", "Profit, Loss & Discount Formulas", "Chap 17 Profits and loss.pdf"),
    ("18", "Data Interpretation (Graphs & Charts)", "CHap 18 Data interpretation.pdf"),
    ("19", "Partnership Business Arithmetic", "Chap 19 Partenership.pdf"),
    ("20", "Averages & Mixtures", "Chap20 Averages.pdf"),
    ("21", "Time and Work Efficiency", "Chap21 Time and work.pdf"),
    ("22", "Time, Speed and Distance (Trains, Boats)", "Chap22 Times speed and distance.pdf"),
]

def combine_pdfs(src_dir, output_path):
    writer = PdfWriter()
    current_page = 0
    
    print(f"Starting PDF merge from: {src_dir}")
    print(f"Target output file: {output_path}\n")

    for ch, title, filename in CHAPTERS:
        file_path = os.path.join(src_dir, filename)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Missing file: {file_path}")
        
        bookmark_title = f"Chapter {ch}: {title}"
        print(f"Adding [{bookmark_title}] (Starts at page {current_page + 1})")
        writer.append(file_path, outline_item=bookmark_title)
        
        # update current page counter
        current_page = len(writer.pages)

    # Set document metadata
    writer.add_metadata({
        "/Title": "Complete Aptitude & Reasoning Classroom Lecture Notes",
        "/Author": "Aptitude Prep Kit",
        "/Subject": "21 Chapters Combined Classroom Lecture Notes with Formulas and Shortcuts",
        "/Keywords": "Aptitude, Reasoning, Quantitative, Placement, Competitive Exams"
    })

    print(f"\nWriting combined PDF ({current_page} pages)...")
    with open(output_path, "wb") as f_out:
        writer.write(f_out)

    file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Successfully generated: {output_path}")
    print(f"Total Pages: {current_page}")
    print(f"File Size: {file_size_mb:.2f} MB")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(current_dir, ".."))
    source_folder = os.path.join(project_root, "Classroom_Notes")
    output_pdf = os.path.join(current_dir, "Complete_Classroom_Notes.pdf")
    
    combine_pdfs(source_folder, output_pdf)
