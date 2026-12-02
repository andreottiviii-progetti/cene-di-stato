# Converte una pagina html scaricata in testo semplice. Uso: python -I -X utf8 giro4_francia_italiani_testo.py file.html > file.txt
import re,html,sys
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S)
t=re.sub(r'<(br|/p|/div|/h\d|/li|/tr)[^>]*>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t))
t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
print(t)
