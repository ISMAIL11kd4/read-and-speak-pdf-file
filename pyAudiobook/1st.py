import pyttsx3 
import PyPDF2
from tkinter.filedialog import askopenfilename

speaker = pyttsx3.init()

book= askopenfilename()
if book:
    pdfreader=PyPDF2.PdfReader(book)
    pages=len(pdfreader.pages)

for num in range(0,pages):
   page=pdfreader.pages[num]
   text=page.extract_text()
if text:
    print(text)
    speaker.say(text)
    speaker.runAndWait()