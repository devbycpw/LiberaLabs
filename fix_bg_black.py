import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# Remove bg-black from section tags.
# Some might have 'bg-black ' or ' bg-black' or 'bg-black"'
# We can just look for class attributes in section tags.
def replace_bg(match):
    tag = match.group(0)
    tag = re.sub(r'\bbg-black\b', '', tag)
    # clean up multiple spaces
    tag = re.sub(r' +', ' ', tag)
    return tag

content = re.sub(r'<section[^>]*>', replace_bg, content)

with open("/Users/rys/LiberaLabs/index.html", "w") as f:
    f.write(content)

print("Removed bg-black from sections.")
