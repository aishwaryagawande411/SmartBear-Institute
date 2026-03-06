import re

content = open('index-BzeXcwCQ.js', encoding='utf-8').read()

# Look for the exact stat array
# It usually looks like [{value:"1",label:STAT_CITIES...},{value:"3",label:STAT_CENTERS...}]
# I will find '"3"' that occurs shortly before 'STAT_CENTERS'
match = re.search(r'(:\"3\"[^{}]*STAT_CENTERS)', content)
if match:
    print("Found exact text to replace:", match.group(1))
    new_text = match.group(1).replace('"3"', '"1"')
    content = content.replace(match.group(1), new_text)
    open('index-BzeXcwCQ.js', 'w', encoding='utf-8').write(content)
    print("Successfully replaced.")
else:
    print("Could not find the exact pattern. Searching broader...")
    
    # Try finding the array containing '24/7'
    match2 = re.search(r'\[{[^{}]*value:"[^"]*"[^{}]*},{[^{}]*value:"3"[^{}]*},{[^{}]*value:"24/7"[^{}]*}\]', content)
    if match2:
        print("Found array:", match2.group(0))
        new_arr = match2.group(0).replace('value:"3"', 'value:"1"')
        content = content.replace(match2.group(0), new_arr)
        open('index-BzeXcwCQ.js', 'w', encoding='utf-8').write(content)
        print("Successfully replaced in array.")
    else:
        print("Still not found.")
