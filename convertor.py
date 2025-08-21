from pdf2docx import Converter

pdf_file = "input.pdf"   # PDF fayling nomi
docx_file = "output.docx"  # Word fayl chiqishi

cv = Converter(pdf_file)
cv.convert(docx_file)  
cv.close()

print("✅ Convert tugadi!")
