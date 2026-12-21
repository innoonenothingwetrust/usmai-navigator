import sys; sys.path.insert(0,'nav'); import ja_lexicon as L
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
SEC={'A':'A · The model','B':'B · Security domains, stages, layers','C':'C · Targets, threats, scopes','D':'D · Industries','E':'E · Navigator','F':'F · Use cases, roles','N':'N · Titles and key sentences','T':'T · Rulings of 17 Nov and USM 1 translator','H':'H · Human translator, 29 Nov'}
dwork=[(e['id'],e['en'],e['ja'],e['note']) for e in L.LEX_D if e['status']=='applied']
dunsure=[(e['id'],e['en'],e['ja'],e['note']) for e in L.LEX_D if e['status']=='unsure']
rows=[]
for e in L.LEX:
    ja,src=e['ja'],e['src']
    if e['id']=='E021': ja,src='作業時間 · 私たちのプロジェクト','human translator 29 Nov (was 作業期間)'
    if '受け取った保護ではない' in ja: ja,src=ja.replace('受け取った','受け取られた'),'human translator 29 Nov (was 受け取った)'
    rows.append((e['id'],e['en'],ja,src))
for e in L.LEX_H:
    if e['status']=='adopt': rows.append((e['id'],e['en'],e['ja'],'human translator 29 Nov'+(' (was '+e['was']+')' if e.get('was') else '')))
openq=[(e['id'],e['en'],e.get('was',''),e['ja']) for e in L.LEX_H if e['status']=='ruling' and e['id']!='H063']
style=[(e['id'],e['en'],e['ja']) for e in L.LEX_H if e['status']=='style']
F='Arial'; thin=Side(style='thin',color='BFBFBF'); B=Border(top=thin,bottom=thin,left=thin,right=thin)
def sheet(ws,head,data,widths,secs=False):
    ws.append(head)
    for c in ws[1]: c.font=Font(name=F,bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='000000'); c.alignment=Alignment(vertical='center',wrap_text=True); c.border=B
    last=None
    for r in data:
        if secs and r[0][0]!=last:
            last=r[0][0]; ws.append([SEC[last]]); n=ws.max_row; ws.merge_cells(start_row=n,start_column=1,end_row=n,end_column=len(head))
            ws.cell(n,1).font=Font(name=F,bold=True); ws.cell(n,1).fill=PatternFill('solid',fgColor='FFC000')
        ws.append(list(r))
        for c in ws[ws.max_row]: c.font=Font(name=F,size=10); c.alignment=Alignment(vertical='top',wrap_text=True); c.border=B
    for i,w in enumerate(widths): ws.column_dimensions['ABCDEF'[i]].width=w
    ws.freeze_panes='A2'; ws.page_setup.orientation='landscape'; ws.page_setup.paperSize=9; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
    ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.print_title_rows='1:1'; ws.oddFooter.center.text='USM Japanese lexicon · 29 November 2026 · page &P of &N'
wb=Workbook(); ws=wb.active; ws.title='Lexicon'
sheet(ws,['ID','English (authoritative)','Japanese','Source of the Japanese'],rows,[8,62,52,40],True)
ws2=wb.create_sheet('Open questions'); sheet(ws2,['ID','English','In force today','Translator wrote'],openq,[8,50,45,45])
ws3=wb.create_sheet('Style'); sheet(ws3,['ID','Subject','Rule (human translator, 29 Nov)'],style,[8,25,100])
ws5=wb.create_sheet('PAE working choices'); sheet(ws5,['ID','English','Japanese used in the PAE lines','Note'],dwork,[8,45,55,50])
ws6=wb.create_sheet('Unsure'); sheet(ws6,['ID','English','Japanese used','The doubt'],dunsure,[8,45,45,60])
ws4=wb.create_sheet('About'); 
for t in ['USM Japanese lexicon','Date: 29 November 2026','Owner: Jacques Remi Francoeur, Spheric Security',f'Entries: {len(rows)}','English is authoritative. One Japanese form per term.','Sources, in order of authority: rulings of Jacques (8, 11, 17 Nov 2026); human translators (USM 1, 17 Nov; decks D1AM1a and D1AM1b, 29 Nov); reviewer; approved draft.','Sheet "Open questions": terms where the translator differs from a ruling; the form in force stays until decided.','Sheet "PAE working choices": the forms Claude used while translating the four lines of the PAEs on 29 November, with no human reviewer.','Sheet "Unsure": forms Claude used but doubts; for Jacques or the translator to rule.','Used by the Navigator, the training modules and the white papers.']:
    ws4.append([t])
for c in ws4['A']: c.font=Font(name=F,size=11); c.alignment=Alignment(wrap_text=True)
ws4['A1'].font=Font(name=F,size=16,bold=True); ws4.column_dimensions['A'].width=110
wb.move_sheet('About',offset=-5)
wb.save('ja683/out/USM_Japanese_Lexicon_2026-11-29.xlsx'); print(len(rows),len(openq),len(style))
