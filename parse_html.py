import re

with open('Festive and corporate event _ Plaza Centre-Ville _ PMG Montreal _ PMG.html', 'r', encoding='utf-8', errors='ignore') as f:
    html = f.read()

# Remove scripts and styles
html = re.sub(r'<script.*?</script>', '', html, flags=re.DOTALL)
html = re.sub(r'<style.*?</style>', '', html, flags=re.DOTALL)

# Extract text
text = re.sub(r'<[^>]+>', ' ', html)
lines = [line.strip() for line in text.split('\n') if len(line.strip()) > 10]

# remove duplicates and nav links
seen = set()
for line in lines:
    if line not in seen and not line.startswith('var '):
        seen.add(line)
        print(line)
