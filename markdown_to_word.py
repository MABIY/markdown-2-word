import pypandoc, os
from docx import Document
from docx.shared import Inches
import os

# def ensure_pandoc():
#     try:
#         pypandoc.get_pandoc_version()
#     except OSError:
#         print("Downloading pandoc...")
#         pypandoc.download_pandoc(targetfolder=".pandoc-bin")
#         os.environ["PATH"] += os.pathsep + os.path.abspath(".pandoc-bin")
#
# ensure_pandoc()

md_content = open("financial_report.md").read()

outputfile = '财务报告_示例.docx'
pypandoc.convert_text(md_content, 'docx', format='md',
                      outputfile=outputfile,
                      extra_args=['--standalone']
                      )

# ------------------------------
# Step 3: 使用 python-docx 打开 Word 进行二次处理
# ------------------------------
doc = Document(outputfile)
footer_text = "示例科技有限公司  |  2025Q3 财务报告"

for section in doc.sections:
    # 普通页脚
    footer = section.footer
    if footer.paragraphs:
        p = footer.paragraphs[0]
        p.text = footer_text
    else:
        p = footer.add_paragraph(footer_text)

    # 首页页脚（如果启用了首页不同）
    # first_footer = section.first_page_footer
    # if first_footer.paragraphs:
    #     p = first_footer.paragraphs[0]
    #     p.text = footer_text
    # else:
    #     p = first_footer.add_paragraph(footer_text)

doc.save('final_财务报告_示例.docx')
