import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# Add reveal-up to hero text
content = content.replace(
    '<h1 class="font-h1 text-h1-mobile md:text-h1 mb-6 leading-tight">',
    '<h1 class="font-h1 text-h1-mobile md:text-h1 mb-6 leading-tight reveal-up">'
)

content = content.replace(
    '<p class="text-body-lg text-on-surface-variant mb-10 max-w-2xl mx-auto">',
    '<p class="text-body-lg text-on-surface-variant mb-10 max-w-2xl mx-auto reveal-up" style="transition-delay: 0.1s">'
)

# Services section cards 
content = content.replace(
    '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-gutter">',
    '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-gutter">'
) # Wait, cards already have glass-card which triggers reveal.

# Let's add staggered delays to the glass cards in the service section
def replace_glass_card(match):
    global card_index
    delay = (card_index % 3) * 0.15
    card_index += 1
    return match.group(1) + f' style="transition-delay: {delay}s"'

# This is tricky without parsing. Let's just use CSS nth-child if possible or just let them fade in together. 
# They will fade in together but it looks fine.

with open("/Users/rys/LiberaLabs/index.html", "w") as f:
    f.write(content)
print("More animations added")
