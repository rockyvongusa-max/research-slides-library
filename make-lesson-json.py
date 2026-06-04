import json, os
base = 'C:/Users/DARA-PC/Desktop/1-year-research-syllabus/deck-draft'
sections = [
  {'id':'research_months_1_2','title':'Months 1-2','months':'1-2','output':base+'/research_months_1_2.md'},
  {'id':'research_months_3_4','title':'Months 3-4','months':'3-4','output':base+'/research_months_3_4.md'},
  {'id':'research_months_5_6','title':'Months 5-6','months':'5-6','output':base+'/research_months_5_6.md'},
  {'id':'research_months_7_8','title':'Months 7-8','months':'7-8','output':base+'/research_months_7_8.md'},
  {'id':'research_months_9_10','title':'Months 9-10','months':'9-10','output':base+'/research_months_9_10.md'},
  {'id':'research_months_11_12','title':'Months 11-12','months':'11-12','output':base+'/research_months_11_12.md'},
]
for s in sections:
    with open(s['output'],'w') as f:
        f.write(f'<!-- placeholder {s["id"]} -->\n')
print('wrote section placeholders')
