from pypdf import PdfReader, PdfWriter
import math

reader = PdfReader("Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, Clifford Stein - Introduction to Algorithms 3rd Edition (2009).pdf")
total_pages = len(reader.pages)

num_files = 35

pages_per_file = math.ceil(total_pages / num_files)

for i in range(num_files):
    writer = PdfWriter()
    start = i * pages_per_file
    end = min(start + pages_per_file, total_pages)

    for j in range(start, end):
        writer.add_page(reader.pages[j])

    writer.write(f"part_{i + 1}.pdf")

print("Done we devide the reference to  35 PDF´s")
