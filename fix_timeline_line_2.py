import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# The current line is:
# <div class="absolute top-1/2 left-1/2 w-[100vw] h-[2px] bg-white/5 -translate-x-1/2 -translate-y-1/2 z-0">
old_line = '<div class="absolute top-1/2 left-1/2 w-[100vw] h-[2px] bg-white/5 -translate-x-1/2 -translate-y-1/2 z-0">'
new_line = '<div class="absolute top-1/2 -left-[50vw] w-[200vw] h-[2px] bg-white/10 -translate-y-1/2 z-0">'

content = content.replace(old_line, new_line)

with open("/Users/rys/LiberaLabs/index.html", "w") as f:
    f.write(content)

print("Updated timeline line to w-[200vw].")
