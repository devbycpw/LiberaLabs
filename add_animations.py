import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# 1. Update the CSS styles to include new animations
style_addition = """
      @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
      }
      .animate-float {
        animation: float 6s ease-in-out infinite;
      }
      .animate-float-delayed {
        animation: float 6s ease-in-out 3s infinite;
      }
      .reveal-up {
        opacity: 0;
        transform: translateY(30px);
        transition: all 0.8s cubic-bezier(0.5, 0, 0, 1);
      }
      .reveal-left {
        opacity: 0;
        transform: translateX(-30px);
        transition: all 0.8s cubic-bezier(0.5, 0, 0, 1);
      }
      .reveal-right {
        opacity: 0;
        transform: translateX(30px);
        transition: all 0.8s cubic-bezier(0.5, 0, 0, 1);
      }
      .reveal-scale {
        opacity: 0;
        transform: scale(0.9);
        transition: all 0.8s cubic-bezier(0.5, 0, 0, 1);
      }
      .revealed {
        opacity: 1 !important;
        transform: translate(0, 0) scale(1) !important;
      }
"""
content = content.replace("    <style>", "    <style>\n" + style_addition)

# 2. Update the JavaScript observer
old_js = """      const observerOptions = { threshold: 0.1 };
      const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("opacity-100", "translate-y-0");
            entry.target.classList.remove("opacity-0", "translate-y-10");
          }
        });
      }, observerOptions);

      document.querySelectorAll(".glass-card").forEach((card) => {
        card.classList.add(
          "transition-all",
          "duration-700",
          "opacity-0",
          "translate-y-10",
        );
        observer.observe(card);
      });"""

new_js = """      const observerOptions = { threshold: 0.1, rootMargin: "0px 0px -50px 0px" };
      const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            // Add slight delay based on index if multiple elements appear at once
            entry.target.classList.add("revealed");
            observer.unobserve(entry.target); // Only animate once
          }
        });
      }, observerOptions);

      // Select all elements that should animate on scroll
      document.querySelectorAll(".reveal-up, .reveal-left, .reveal-right, .reveal-scale, .glass-card").forEach((el, index) => {
        // Ensure glass-cards also use the reveal-up style if they don't have a specific one
        if(el.classList.contains('glass-card') && !el.classList.contains('reveal-up') && !el.classList.contains('reveal-left') && !el.classList.contains('reveal-right') && !el.classList.contains('reveal-scale')){
            el.classList.add("reveal-up");
        }
        observer.observe(el);
      });"""
content = content.replace(old_js, new_js)

# 3. Add classes to HTML elements using regex
# Add reveal-up to all h1, h2, h3, and p tags that don't already have it
content = re.sub(r'(<h[123][^>]*class=")([^"]*)(")', lambda m: m.group(1) + m.group(2) + ' reveal-up' + m.group(3) if 'reveal' not in m.group(2) else m.group(0), content)

# Wait, let's be careful with regex on HTML.
# Instead of replacing all 'p' tags, we can replace specifically known sections. Let's do headers.
content = content.replace('<h2 class="font-h2 text-h2 md:text-5xl">', '<h2 class="font-h2 text-h2 md:text-5xl reveal-up">')
content = content.replace('<h2 class="font-h2 text-h2 mb-4">', '<h2 class="font-h2 text-h2 mb-4 reveal-up">')
content = content.replace('<h2 class="font-h2 text-h2 mb-6">', '<h2 class="font-h2 text-h2 mb-6 reveal-up">')

# Let's add float to the hero images
# In hero section:
content = content.replace('class="absolute -right-20 -top-20 w-96 h-96 bg-primary/20 blur-[100px] rounded-full"', 'class="absolute -right-20 -top-20 w-96 h-96 bg-primary/20 blur-[100px] rounded-full animate-float"')
content = content.replace('class="absolute -left-20 -bottom-20 w-80 h-80 bg-cyan-500/10 blur-[80px] rounded-full"', 'class="absolute -left-20 -bottom-20 w-80 h-80 bg-cyan-500/10 blur-[80px] rounded-full animate-float-delayed"')

# Let's add reveal-up to the form and buttons
content = content.replace('<form class="space-y-8">', '<form class="space-y-8 reveal-up" style="transition-delay: 0.2s">')
content = content.replace('<a\n          href="#contact"', '<a\n          href="#contact"\n          style="transition-delay: 0.2s"')
if 'class="bg-ultraviolet text-white px-10 py-5 rounded-full font-label-sm text-label-sm glow-purple active:scale-95 transition-all flex items-center mx-auto space-x-3 group w-max"' in content:
    content = content.replace('class="bg-ultraviolet text-white px-10 py-5 rounded-full font-label-sm text-label-sm glow-purple active:scale-95 transition-all flex items-center mx-auto space-x-3 group w-max"', 'class="bg-ultraviolet text-white px-10 py-5 rounded-full font-label-sm text-label-sm glow-purple active:scale-95 transition-all flex items-center mx-auto space-x-3 group w-max reveal-up"')

# Let's add floating animation to the hero mockups if any exist. There is a "3D Cube / Abstract Shape Placeholder"
content = content.replace('class="absolute inset-0 bg-gradient-to-tr from-primary/20 to-transparent mix-blend-overlay"', 'class="absolute inset-0 bg-gradient-to-tr from-primary/20 to-transparent mix-blend-overlay animate-float"')

with open("/Users/rys/LiberaLabs/index.html", "w") as f:
    f.write(content)
print("Animations added")
