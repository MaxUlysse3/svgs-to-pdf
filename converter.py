from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from PyPDF2 import PdfMerger

num = int(input("Number of files : "))

if num < 1:
    raise ValueError

pdf_list = []

for i in range(num):
    name_svg = f"converter/score_{i}.svg"
    name_pdf = f"converter/score_{i}.pdf"

    pdf_list.append(name_pdf)

    drawing = svg2rlg(name_svg)
    renderPDF.drawToFile(drawing, name_pdf)

merger = PdfMerger()

for i in pdf_list:
    merger.append(i)

merger.write("converter/result.pdf")

merger.close()
