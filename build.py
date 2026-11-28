from pathlib import Path
import re
ROOT=Path(__file__).resolve().parent
for page in sorted((ROOT/'source/pages').glob('*.html')):
    text=page.read_text(encoding='utf-8')
    for css in (ROOT/'source/shared').glob('*.css'):
        pattern=r'<link\b(?=[^>]*\bhref=["\']'+re.escape(css.name)+r'["\'])[^>]*>'
        text=re.sub(pattern,lambda m:'<style data-shared="'+css.name+'">\n'+css.read_text(encoding='utf-8')+'\n</style>',text,flags=re.I)
    for js in (ROOT/'source/shared').glob('*.js'):
        pattern=r'<script\b(?=[^>]*\bsrc=["\']'+re.escape(js.name)+r'["\'])[^>]*>\s*</script>'
        text=re.sub(pattern,lambda m:'<script data-shared="'+js.name+'">\n'+js.read_text(encoding='utf-8').replace('</script','<\\/script')+'\n</script>',text,flags=re.I)
    (ROOT/page.name).write_text(text,encoding='utf-8')
print('Built',len(list((ROOT/'source/pages').glob('*.html'))),'HTML pages.')
