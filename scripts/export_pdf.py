import os, subprocess
html = r'C:\Users\35074\Desktop\biomechanics_output\basketball_an\体能报告.html'
pdf = r'C:\Users\35074\Desktop\biomechanics_output\basketball_an\体能报告.pdf'
edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(edge):
    edge = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
abs_path = 'file:///C:/Users/35074/Desktop/biomechanics_output/basketball_an/' + '体能报告.html'
print(f'Exporting {os.path.getsize(html)//1024//1024}MB HTML via {edge}...')
result = subprocess.run([edge, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
    '--print-to-pdf=' + pdf, abs_path], capture_output=True, timeout=120)
if os.path.exists(pdf):
    print(f'PDF: {os.path.getsize(pdf)//1024//1024}MB')
else:
    print('PDF failed')
    print(result.stderr[:300] if result.stderr else 'no error')
