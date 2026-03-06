
import re

content = open('index-BzeXcwCQ.js', encoding='utf-8').read()

# Search for any string that looks like an image file
matches = re.findall(r'/assets/[a-zA-Z0-9_\-]+\.(?:png|jpg|webp|svg|jpeg)', content)
print("ASSETS IMAGES:")
for m in set(matches):
    print(m)

# Search for standalone filename strings 
matches2 = re.findall(r'\"[a-zA-Z0-9_\-]+\.(?:png|jpg|webp)\"', content)
print("\nSTANDALONE IMAGES:")
for m in set(matches2):
    print(m)

# Search for base64 encoded png
b64_matches = re.findall(r'data:image/png;base64,[A-Za-z0-9+/=]+', content)
print(f"\nBASE64 PNGs: {len(b64_matches)}")
if b64_matches:
    print(b64_matches[0][:100] + "...")

# Also search for "LOGO_PRIMARY"
idx = content.find('LOGO_PRIMARY')
if idx >= 0:
    print("\nLOGO_PRIMARY IS AROUND HERE:")
    print(repr(content[max(0, idx-100) : min(len(content), idx+200)]))

