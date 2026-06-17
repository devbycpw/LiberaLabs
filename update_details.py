import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# 1. Replace "Liberal Tech" with "Libera Labs"
content = content.replace("Liberal Tech", "Libera Labs")
content = content.replace("liberaltech.id", "liberalabs.id") # Just in case

# 2. Replace Email
content = content.replace("hello@liberaltech.id", "libera.code@gmail.com")

# 3. Replace Phone Number
content = content.replace("+62 812-3456-7890", "085334887415")

# 4. Find the Instagram link in the footer to update it.
# The footer currently has:
# <a href="#" class="w-10 h-10 rounded-full border border-white/10 flex items-center justify-center hover:bg-white/5 transition-colors">
#   <span class="material-symbols-outlined text-sm" data-icon="share">share</span>
# </a>
# We can change "share" icon to something representing instagram, or just text, but we don't have an IG icon natively in material symbols out of the box unless it's a specific social pack. We can use "@libera.labs" text or update the href.
