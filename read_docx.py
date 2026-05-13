import zipfile
import xml.etree.ElementTree as ET

def read_docx(path):
    try:
        with zipfile.ZipFile(path) as docx:
            tree = ET.XML(docx.read('word/document.xml'))
            with open('output.txt', 'w', encoding='utf-8') as f:
                for p in tree.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
                    texts = [node.text for node in p.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t') if node.text]
                    if texts:
                        f.write(''.join(texts) + '\n')
    except Exception as e:
        print(f"Error: {e}")

read_docx("SIX MEN'S MORRIS_aaah (1).docx")
