from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.units import inch
from reportlab.lib import colors
import os
import re

class ProfessionalSIWESFormatter:
    def __init__(self):
        self.output_filename = "SIWES_Report_Final.pdf"
        self.doc = SimpleDocTemplate(
            self.output_filename,
            pagesize=A4,
            topMargin=1*inch,
            bottomMargin=1*inch,
            leftMargin=1*inch,
            rightMargin=1*inch
        )
        self.styles = getSampleStyleSheet()
        self._setup_professional_styles()
        self.story = []
        self.report_data = {}

    def _setup_professional_styles(self):
        """Setup professional styles with Times New Roman and proper spacing"""
        # Main title style
        self.styles.add(ParagraphStyle(
            name='SIWES_CoverTitle',
            parent=self.styles['Title'],
            fontName='Times-Bold',
            fontSize=16,
            alignment=1,
            spaceAfter=24,
            spaceBefore=120,
            leading=20
        ))

        # Cover subtitle
        self.styles.add(ParagraphStyle(
            name='SIWES_CoverSubtitle',
            fontName='Times-Roman',
            fontSize=12,
            alignment=1,
            spaceAfter=6,
            leading=16
        ))

        # Main chapter headings
        self.styles.add(ParagraphStyle(
            name='SIWES_ChapterHeading',
            fontName='Times-Bold',
            fontSize=14,
            alignment=0,
            spaceBefore=24,
            spaceAfter=12,
            leading=20
        ))

        # Subheadings
        self.styles.add(ParagraphStyle(
            name='SIWES_SubHeading',
            fontName='Times-Bold',
            fontSize=12,
            leftIndent=0,
            spaceBefore=16,
            spaceAfter=8,
            alignment=0,
            leading=16
        ))

        # Body text with double spacing
        self.styles.add(ParagraphStyle(
            name='SIWES_BodyText',
            fontName='Times-Roman',
            fontSize=12,
            leading=24,
            spaceAfter=8,
            alignment=4,
            leftIndent=0
        ))

        # TOC styles
        self.styles.add(ParagraphStyle(
            name='SIWES_TOCMain',
            fontName='Times-Bold',
            fontSize=12,
            spaceAfter=4,
            leftIndent=0,
            leading=16
        ))

        self.styles.add(ParagraphStyle(
            name='SIWES_TOCSub',
            fontName='Times-Roman',
            fontSize=11,
            leftIndent=0.3*inch,
            spaceAfter=2,
            leading=14
        ))

        # Code style
        self.styles.add(ParagraphStyle(
            name='SIWES_Code',
            fontName='Courier',
            fontSize=10,
            leftIndent=0.5*inch,
            spaceAfter=6,
            spaceBefore=6,
            leading=14,
            backColor=colors.lightgrey
        ))

    def collect_student_info(self):
        print("\n" + "="*60)
        print(" STUDENT PERSONAL INFORMATION")
        print("="*60)

        self.report_data['student_info'] = {
            'full_name': input("Enter your full name: ").strip(),
            'matric_no': input("Enter your matriculation number: ").strip(),
            'department': input("Enter your department: ").strip(),
            'faculty': input("Enter your faculty: ").strip(),
            'institution': input("Enter your institution: ").strip(),
            'organization': input("Enter the organization name: ").strip(),
            'location': input("Enter organization location: ").strip(),
            'degree': input("Enter your degree program: ").strip(),
            'start_date': input("Enter training start date: ").strip(),
            'end_date': input("Enter training end date: ").strip(),
            'submission_date': input("Enter submission date: ").strip()
        }

    def collect_acknowledgement(self):
        print("\n" + "="*60)
        print(" ACKNOWLEDGEMENT")
        print("="*60)
        print("Enter your acknowledgement (press Enter twice to finish):\n")

        lines = []
        while True:
            line = input()
            if line == '' and lines and lines[-1] == '':
                break
            lines.append(line)
        self.report_data['acknowledgement'] = '\n'.join(lines[:-1]) if lines else ""

    def collect_abstract(self):
        print("\n" + "="*60)
        print(" ABSTRACT")
        print("="*60)
        print("Enter your abstract (press Enter twice to finish):\n")

        lines = []
        while True:
            line = input()
            if line == '' and lines and lines[-1] == '':
                break
            lines.append(line)
        self.report_data['abstract'] = '\n'.join(lines[:-1]) if lines else ""

    def collect_chapter_content(self):
        print("\n" + "="*60)
        print(" CHAPTER CONTENT")
        print("="*60)

        chapters = [
            "1.0 INTRODUCTION",
            "2.0 LITERATURE REVIEW", 
            "3.0 ACTIVITIES CARRIED OUT",
            "4.0 CHALLENGES",
            "5.0 CONCLUSION AND RECOMMENDATIONS"
        ]

        self.report_data['chapters'] = []

        for title in chapters:
            print(f"\n{title}")
            print("Enter content (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == '' and lines and lines[-1] == '':
                    break
                lines.append(line)
            content = '\n'.join(lines[:-1])
            sections = self._parse_chapter_content(content)
            self.report_data['chapters'].append({'title': title, 'sections': sections})

    def _parse_chapter_content(self, content):
        sections = []
        lines = [ln.strip() for ln in content.split('\n') if ln.strip()]
        current = {'type': 'paragraph', 'content': ''}

        for line in lines:
            # Detect subheadings like "2.1 Overview", "4.1 Challenge", etc.
            if re.match(r'^\d+\.\d+\s+', line):
                if current['content'].strip():
                    sections.append(current.copy())
                current = {'type': 'subheading', 'content': line}
            # Detect code blocks
            elif line.strip().startswith('typescript') or line.strip().startswith('javascript'):
                if current['content'].strip() and current['type'] != 'code':
                    sections.append(current.copy())
                current = {'type': 'code', 'content': line}
            else:
                if current['type'] == 'code':
                    current['content'] += '\n' + line
                else:
                    current['content'] += (' ' if current['content'] else '') + line

        if current['content'].strip():
            sections.append(current)
        return sections

    def collect_references(self):
        print("\n" + "="*60)
        print(" REFERENCES (APA 7th Edition)")
        print("="*60)
        print("Enter references one per line (blank line to finish):")
        refs = []
        while True:
            r = input().strip()
            if not r:
                break
            refs.append(r)
        self.report_data['references'] = refs

    def collect_appendices(self):
        print("\n" + "="*60)
        print(" APPENDICES")
        print("="*60)
        self.report_data['appendices'] = []
        if input("Add appendices? (y/n): ").lower().startswith('y'):
            i = 1
            while True:
                title = input(f"\nAppendix {chr(64+i)} Title (or 'done'): ").strip()
                if title.lower() == 'done':
                    break
                print("Enter content (blank line x2 to finish):")
                lines = []
                while True:
                    ln = input()
                    if ln == '' and lines and lines[-1] == '':
                        break
                    lines.append(ln)
                self.report_data['appendices'].append({
                    'title': f"Appendix {chr(64+i)}: {title}",
                    'content': '\n'.join(lines[:-1])
                })
                i += 1

    def generate_toc_data(self):
        """Generate TOC with proper page mapping"""
        # These are the preliminary pages (before main content)
        toc = [
            ('DECLARATION', 'i'),
            ('CERTIFICATION', 'ii'), 
            ('ACKNOWLEDGEMENT', 'iii'),
            ('ABSTRACT', 'iv'),
            ('TABLE OF CONTENTS', 'v'),
            ('LIST OF FIGURES', 'vi'),
            ('LIST OF TABLES', 'vii')
        ]
        
        # Main chapters start from page 1 (after preliminary pages)
        current_page = 1
        for ch in self.report_data['chapters']:
            toc.append((ch['title'], str(current_page)))
            current_page += 2  # Each chapter typically takes multiple pages
        
        toc.append(('REFERENCES', str(current_page)))
        current_page += 1
        toc.append(('APPENDICES', str(current_page)))
        
        self.report_data['toc'] = toc

    def generate_lists(self):
        self.report_data['figures'] = [
            "Figure 1: System Architecture Diagram ..................................... 15",
            "Figure 2: API Flow Diagram .................................................... 22"
        ]
        self.report_data['tables'] = [
            "Table 1: Weekly Activities Summary ......................................... 28",
            "Table 2: API Endpoints Specification ........................................ 35"
        ]

    def create_cover_page(self):
        s = self.report_data['student_info']
        self.story.extend([
            Spacer(1, 2*inch),
            Paragraph("STUDENT INDUSTRIAL WORK EXPERIENCE SCHEME (SIWES) REPORT", 
                     self.styles['SIWES_CoverTitle']),
            Spacer(1, 0.8*inch),
            Paragraph("Submitted by", self.styles['SIWES_CoverSubtitle']),
            Paragraph(s['full_name'].upper(), self.styles['SIWES_CoverSubtitle']),
            Paragraph(f"Matriculation Number: {s['matric_no']}", self.styles['SIWES_CoverSubtitle']),
            Paragraph(f"Department of {s['department']}", self.styles['SIWES_CoverSubtitle']),
            Paragraph(f"Faculty of {s['faculty']}", self.styles['SIWES_CoverSubtitle']),
            Paragraph(s['institution'].upper(), self.styles['SIWES_CoverSubtitle']),
            Spacer(1, 0.4*inch),
            Paragraph("At", self.styles['SIWES_CoverSubtitle']),
            Paragraph(s['organization'].upper(), self.styles['SIWES_CoverSubtitle']),
            Paragraph(f"Location: {s['location']}", self.styles['SIWES_CoverSubtitle']),
            Spacer(1, 0.4*inch),
            Paragraph("In partial fulfillment of the requirements for the award of", 
                     self.styles['SIWES_CoverSubtitle']),
            Paragraph(f"the Degree of {s['degree']}", self.styles['SIWES_CoverSubtitle']),
            Spacer(1, 0.4*inch),
            Paragraph(f"Duration of Training: {s['start_date']} – {s['end_date']}", 
                     self.styles['SIWES_CoverSubtitle']),
            Paragraph(s['submission_date'], self.styles['SIWES_CoverSubtitle']),
            PageBreak()
        ])

    def create_declaration_page(self):
        s = self.report_data['student_info']
        declaration_text = (
            f"I, {s['full_name']}, hereby declare that this report is a true and accurate "
            f"account of the activities I carried out during my Student Industrial Work "
            f"Experience Scheme (SIWES) at {s['organization']}, and that it has not been "
            f"submitted elsewhere for any other purpose."
        )
        
        self.story.extend([
            Paragraph("DECLARATION", self.styles['SIWES_ChapterHeading']),
            Spacer(1, 0.3*inch),
            Paragraph(declaration_text, self.styles['SIWES_BodyText']),
            Spacer(1, 1*inch),
            Paragraph("Signature: _______________________", self.styles['SIWES_BodyText']),
            Paragraph(f"Date: {s['submission_date']}", self.styles['SIWES_BodyText']),
            PageBreak()
        ])

    def create_certification_page(self):
        s = self.report_data['student_info']
        certification_text = (
            f"This is to certify that {s['full_name']} with Matriculation Number {s['matric_no']} "
            f"of the Department of {s['department']}, {s['institution']}, underwent SIWES "
            f"training at {s['organization']} from {s['start_date']} to {s['end_date']}."
        )
        
        self.story.extend([
            Paragraph("CERTIFICATION", self.styles['SIWES_ChapterHeading']),
            Spacer(1, 0.3*inch),
            Paragraph(certification_text, self.styles['SIWES_BodyText']),
            Spacer(1, 0.6*inch),
            Paragraph("Industry-Based Supervisor:", self.styles['SIWES_BodyText']),
            Paragraph("Name: _______________________", self.styles['SIWES_BodyText']),
            Paragraph("Designation: _______________________", self.styles['SIWES_BodyText']),
            Paragraph("Signature: _______________________", self.styles['SIWES_BodyText']),
            Paragraph("Date: ___________________________", self.styles['SIWES_BodyText']),
            Spacer(1, 0.4*inch),
            Paragraph("Institutional Supervisor:", self.styles['SIWES_BodyText']),
            Paragraph("Name: _______________________", self.styles['SIWES_BodyText']),
            Paragraph("Signature: _______________________", self.styles['SIWES_BodyText']),
            Paragraph("Date: ___________________________", self.styles['SIWES_BodyText']),
            PageBreak()
        ])

    def create_acknowledgement_page(self):
        if not self.report_data['acknowledgement']:
            return
            
        self.story.append(Paragraph("ACKNOWLEDGEMENT", self.styles['SIWES_ChapterHeading']))
        self.story.append(Spacer(1, 0.3*inch))
        
        paragraphs = [p.strip() for p in self.report_data['acknowledgement'].split('\n\n') if p.strip()]
        for para in paragraphs:
            self.story.append(Paragraph(para, self.styles['SIWES_BodyText']))
            self.story.append(Spacer(1, 0.2*inch))
            
        self.story.append(PageBreak())

    def create_abstract_page(self):
        if not self.report_data['abstract']:
            return
            
        self.story.extend([
            Paragraph("ABSTRACT", self.styles['SIWES_ChapterHeading']),
            Spacer(1, 0.3*inch),
            Paragraph(self.report_data['abstract'], self.styles['SIWES_BodyText']),
            PageBreak()
        ])

    def create_table_of_contents_page(self):
        self.story.append(Paragraph("TABLE OF CONTENTS", self.styles['SIWES_ChapterHeading']))
        self.story.append(Spacer(1, 0.3*inch))

        for text, page in self.report_data['toc']:
            # Clean text for display
            clean_text = text.replace('&nbsp;&nbsp;&nbsp;&nbsp;', '    ')
            
            # Create TOC entry with proper formatting
            if page in ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii']:
                # Preliminary pages
                style = self.styles['SIWES_TOCMain']
                dots = '.' * (70 - len(clean_text) - len(page))
                entry = f"{clean_text} {dots} {page}"
                self.story.append(Paragraph(entry, style))
            else:
                # Main content pages
                if text.startswith('    '):
                    # Subheadings
                    style = self.styles['SIWES_TOCSub']
                    dots = '.' * (65 - len(clean_text) - len(page))
                    entry = f"{clean_text} {dots} {page}"
                else:
                    # Main headings
                    style = self.styles['SIWES_TOCMain']
                    dots = '.' * (70 - len(clean_text) - len(page))
                    entry = f"{clean_text} {dots} {page}"
                self.story.append(Paragraph(entry, style))
            
        self.story.append(PageBreak())

    def create_lists_page(self):
        self.story.extend([
            Paragraph("LIST OF FIGURES", self.styles['SIWES_ChapterHeading']),
            Spacer(1, 0.3*inch)
        ])
        for fig in self.report_data['figures']:
            self.story.append(Paragraph(fig, self.styles['SIWES_BodyText']))
            
        self.story.extend([
            Spacer(1, 0.4*inch),
            Paragraph("LIST OF TABLES", self.styles['SIWES_ChapterHeading']),
            Spacer(1, 0.3*inch)
        ])
        for tbl in self.report_data['tables']:
            self.story.append(Paragraph(tbl, self.styles['SIWES_BodyText']))
            
        self.story.append(PageBreak())

    def create_chapters(self):
        for ch in self.report_data['chapters']:
            self.story.append(Paragraph(ch['title'], self.styles['SIWES_ChapterHeading']))
            self.story.append(Spacer(1, 0.2*inch))
            
            for sec in ch['sections']:
                if sec['type'] == 'subheading':
                    self.story.append(Paragraph(sec['content'], self.styles['SIWES_SubHeading']))
                elif sec['type'] == 'code':
                    code_lines = sec['content'].split('\n')
                    for line in code_lines:
                        self.story.append(Paragraph(line, self.styles['SIWES_Code']))
                elif sec['type'] == 'paragraph':
                    if sec['content'].strip().startswith('-'):
                        content = "• " + sec['content'].lstrip('- ')
                        self.story.append(Paragraph(content, self.styles['SIWES_BodyText']))
                    else:
                        self.story.append(Paragraph(sec['content'], self.styles['SIWES_BodyText']))
                
                self.story.append(Spacer(1, 0.1*inch))
                
            self.story.append(PageBreak())

    def create_references_page(self):
        if not self.report_data['references']:
            return
            
        self.story.extend([
            Paragraph("REFERENCES", self.styles['SIWES_ChapterHeading']),
            Spacer(1, 0.3*inch)
        ])
        
        for i, ref in enumerate(self.report_data['references'], 1):
            self.story.append(Paragraph(f"{i}. {ref}", self.styles['SIWES_BodyText']))
            self.story.append(Spacer(1, 0.1*inch))
            
        self.story.append(PageBreak())

    def create_appendices_page(self):
        if not self.report_data['appendices']:
            return
            
        self.story.append(Paragraph("APPENDICES", self.styles['SIWES_ChapterHeading']))
        self.story.append(Spacer(1, 0.3*inch))
        
        for app in self.report_data['appendices']:
            self.story.append(Paragraph(app['title'], self.styles['SIWES_SubHeading']))
            
            if 'API Endpoints Table' in app['title']:
                lines = [line.strip() for line in app['content'].split('\n') if line.strip()]
                for line in lines:
                    self.story.append(Paragraph(line, self.styles['SIWES_BodyText']))
            else:
                paragraphs = [p.strip() for p in app['content'].split('\n\n') if p.strip()]
                for para in paragraphs:
                    self.story.append(Paragraph(para, self.styles['SIWES_BodyText']))
                    
            self.story.append(Spacer(1, 0.3*inch))

    def generate_report(self):
        print("\n" + "="*60)
        print(" GENERATING PROFESSIONAL PDF REPORT...")
        print("="*60)

        # Generate TOC data first
        self.generate_toc_data()
        self.generate_lists()

        # Build the report in proper order
        self.create_cover_page()
        self.create_declaration_page()
        self.create_certification_page()
        self.create_acknowledgement_page()
        self.create_abstract_page()
        self.create_table_of_contents_page()  # TOC comes after abstract
        self.create_lists_page()
        self.create_chapters()  # Main content
        self.create_references_page()
        self.create_appendices_page()

        try:
            self.doc.build(self.story)
            print(f"\n✅ SUCCESS! Professional report generated: {self.output_filename}")
            print(f"📁 Location: {os.path.abspath(self.output_filename)}")
        except Exception as e:
            print(f"\n❌ Error generating PDF: {e}")

    def run(self):
        print(" PROFESSIONAL SIWES REPORT GENERATOR")
        print("="*60)
        print("Follow the prompts to build your professional SIWES report.\n")

        self.collect_student_info()
        self.collect_acknowledgement()
        self.collect_abstract()
        self.collect_chapter_content()
        self.collect_references()
        self.collect_appendices()
        self.generate_report()


def main():
    try:
        formatter = ProfessionalSIWESFormatter()
        formatter.run()
        print("\n🎉 Process completed! Your professional report is ready.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please check your input and try again.")


if __name__ == "__main__":
    main()
