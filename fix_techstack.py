import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# Let's extract the tech-stack section to see what's in it
tech_stack_match = re.search(r'<section[^>]*id="tech-stack"[^>]*>.*?</section>', content, re.DOTALL)
if tech_stack_match:
    print(tech_stack_match.group(0))
else:
    print("Not found")
