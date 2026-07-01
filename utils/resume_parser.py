import fitz
import re

def extract_text(pdf_path):

    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    doc.close()

    return text


def extract_email(text):

    emails = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return emails[0] if emails else "Not Found"


def extract_phone(text):

    phones = re.findall(
        r"\+?\d[\d -]{8,12}\d",
        text
    )

    return phones[0] if phones else "Not Found"


def extract_name(text):

    lines = text.split("\n")

    for line in lines[:5]:

        if len(line.split()) >= 2 and len(line) < 40:
            return line

    return "Not Found"


SKILLS = [
    "Python","Java","C","C++","SQL",
    "Machine Learning","Deep Learning",
    "Artificial Intelligence",
    "HTML","CSS","JavaScript",
    "React","Flask","Django",
    "TensorFlow","PyTorch",
    "Git","Docker","Power BI","Excel"
]


def extract_skills(text):

    found=[]

    for skill in SKILLS:

        if skill.lower() in text.lower():
            found.append(skill)

    return found


def extract_section(text, keywords):

    text_lower=text.lower()

    for keyword in keywords:

        pos=text_lower.find(keyword.lower())

        if pos!=-1:

            return text[pos:pos+600]

    return "Not Found"