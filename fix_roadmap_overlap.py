import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

new_desktop_timeline = """        <!-- Desktop Timeline -->
        <div class="hidden lg:block relative mt-32 mb-16">
          <!-- The Glowing Horizontal Line -->
          <div class="absolute top-1/2 left-0 w-full h-[2px] bg-white/5 -translate-y-1/2 z-0">
             <!-- Animated glow -->
             <div class="w-1/3 h-full bg-gradient-to-r from-transparent via-primary to-transparent animate-[marquee-right_3s_linear_infinite]"></div>
          </div>

          <div class="grid grid-cols-4 grid-rows-2 gap-x-6 relative z-10">
            
            <!-- Phase 1 (Top) -->
            <div class="col-start-1 row-start-1 flex flex-col justify-end pb-12 relative group">
              <!-- Card -->
              <div class="glass-card w-full p-6 rounded-3xl relative transition-all duration-500 hover:-translate-y-2 hover:shadow-[0_10px_30px_-15px_rgba(147,51,234,0.4)] hover:border-primary/40 bg-black/40 backdrop-blur-2xl reveal-up">
                <div class="absolute -bottom-3 left-1/2 -translate-x-1/2 w-6 h-6 bg-[#0e0e13] border-b border-r border-white/5 rotate-45 group-hover:border-primary/40 transition-colors duration-500 z-[-1]"></div>
                <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-2 block">Phase 01</span>
                <h4 class="font-bold text-xl mb-3 text-white group-hover:text-primary-fixed transition-colors">Discussion</h4>
                <p class="text-on-surface-variant text-sm leading-relaxed">Berdiskusi mendalam untuk memahami akar masalah bisnis Anda.</p>
              </div>
              
              <!-- Node -->
              <div class="absolute -bottom-8 left-1/2 -translate-x-1/2 w-16 h-16 rounded-full bg-black border-4 border-[#0e0e13] flex items-center justify-center z-20 group-hover:shadow-[0_0_30px_rgba(147,51,234,0.4)] group-hover:scale-110 group-hover:border-primary/20 transition-all duration-500">
                <div class="w-12 h-12 rounded-full bg-gradient-to-br from-primary/30 to-primary/5 flex items-center justify-center border border-primary/30 shadow-[inset_0_0_10px_rgba(147,51,234,0.2)]">
                  <span class="material-symbols-outlined text-primary text-2xl" style="font-variation-settings: 'FILL' 1;">forum</span>
                </div>
              </div>
            </div>

            <!-- Phase 2 (Bottom) -->
            <div class="col-start-2 row-start-2 flex flex-col justify-start pt-12 relative group">
              <!-- Node -->
              <div class="absolute -top-8 left-1/2 -translate-x-1/2 w-16 h-16 rounded-full bg-black border-4 border-[#0e0e13] flex items-center justify-center z-20 group-hover:shadow-[0_0_30px_rgba(147,51,234,0.4)] group-hover:scale-110 group-hover:border-primary/20 transition-all duration-500">
                <div class="w-12 h-12 rounded-full bg-gradient-to-br from-primary/30 to-primary/5 flex items-center justify-center border border-primary/30 shadow-[inset_0_0_10px_rgba(147,51,234,0.2)]">
                  <span class="material-symbols-outlined text-primary text-2xl" style="font-variation-settings: 'FILL' 1;">terminal</span>
                </div>
              </div>
              
              <!-- Card -->
              <div class="glass-card w-full p-6 rounded-3xl relative transition-all duration-500 hover:translate-y-2 hover:shadow-[0_10px_30px_-15px_rgba(147,51,234,0.4)] hover:border-primary/40 bg-black/40 backdrop-blur-2xl reveal-up" style="transition-delay: 0.1s">
                <div class="absolute -top-3 left-1/2 -translate-x-1/2 w-6 h-6 bg-[#0e0e13] border-t border-l border-white/5 rotate-45 group-hover:border-primary/40 transition-colors duration-500 z-[-1]"></div>
                <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-2 block">Phase 02</span>
                <h4 class="font-bold text-xl mb-3 text-white group-hover:text-primary-fixed transition-colors">Developing</h4>
                <p class="text-on-surface-variant text-sm leading-relaxed">Engineering presisi untuk solusi Web & Mobile Development.</p>
              </div>
            </div>

            <!-- Phase 3 (Top) -->
            <div class="col-start-3 row-start-1 flex flex-col justify-end pb-12 relative group">
              <!-- Card -->
              <div class="glass-card w-full p-6 rounded-3xl relative transition-all duration-500 hover:-translate-y-2 hover:shadow-[0_10px_30px_-15px_rgba(147,51,234,0.4)] hover:border-primary/40 bg-black/40 backdrop-blur-2xl reveal-up" style="transition-delay: 0.2s">
                <div class="absolute -bottom-3 left-1/2 -translate-x-1/2 w-6 h-6 bg-[#0e0e13] border-b border-r border-white/5 rotate-45 group-hover:border-primary/40 transition-colors duration-500 z-[-1]"></div>
                <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-2 block">Phase 03</span>
                <h4 class="font-bold text-xl mb-3 text-white group-hover:text-primary-fixed transition-colors">Deliver</h4>
                <p class="text-on-surface-variant text-sm leading-relaxed">Menyerahkan produk digital yang stabil, siap pakai, dan tepat waktu.</p>
              </div>
              
              <!-- Node -->
              <div class="absolute -bottom-8 left-1/2 -translate-x-1/2 w-16 h-16 rounded-full bg-black border-4 border-[#0e0e13] flex items-center justify-center z-20 group-hover:shadow-[0_0_30px_rgba(147,51,234,0.4)] group-hover:scale-110 group-hover:border-primary/20 transition-all duration-500">
                <div class="w-12 h-12 rounded-full bg-gradient-to-br from-primary/30 to-primary/5 flex items-center justify-center border border-primary/30 shadow-[inset_0_0_10px_rgba(147,51,234,0.2)]">
                  <span class="material-symbols-outlined text-primary text-2xl" style="font-variation-settings: 'FILL' 1;">package_2</span>
                </div>
              </div>
            </div>

            <!-- Phase 4 (Bottom) -->
            <div class="col-start-4 row-start-2 flex flex-col justify-start pt-12 relative group">
              <!-- Node -->
              <div class="absolute -top-8 left-1/2 -translate-x-1/2 w-16 h-16 rounded-full bg-black border-4 border-[#0e0e13] flex items-center justify-center z-20 group-hover:shadow-[0_0_30px_rgba(147,51,234,0.4)] group-hover:scale-110 group-hover:border-primary/20 transition-all duration-500">
                <div class="w-12 h-12 rounded-full bg-gradient-to-br from-primary/30 to-primary/5 flex items-center justify-center border border-primary/30 shadow-[inset_0_0_10px_rgba(147,51,234,0.2)]">
                  <span class="material-symbols-outlined text-primary text-2xl" style="font-variation-settings: 'FILL' 1;">autorenew</span>
                </div>
              </div>
              
              <!-- Card -->
              <div class="glass-card w-full p-6 rounded-3xl relative transition-all duration-500 hover:translate-y-2 hover:shadow-[0_10px_30px_-15px_rgba(147,51,234,0.4)] hover:border-primary/40 bg-black/40 backdrop-blur-2xl reveal-up" style="transition-delay: 0.3s">
                <div class="absolute -top-3 left-1/2 -translate-x-1/2 w-6 h-6 bg-[#0e0e13] border-t border-l border-white/5 rotate-45 group-hover:border-primary/40 transition-colors duration-500 z-[-1]"></div>
                <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-2 block">Phase 04</span>
                <h4 class="font-bold text-xl mb-3 text-white group-hover:text-primary-fixed transition-colors">Repeat</h4>
                <p class="text-on-surface-variant text-sm leading-relaxed">Dukungan berkelanjutan, maintenance, dan scaling sistem dengan AI Automation.</p>
              </div>
            </div>

          </div>
        </div>"""

start_pattern = r'<!-- Desktop Timeline -->'
start_match = re.search(start_pattern, content)

if start_match:
    start_idx = start_match.start()
    end_idx = content.find('<!-- Mobile Timeline (Vertical) -->', start_idx)
    
    new_content = content[:start_idx] + new_desktop_timeline + '\n\n        ' + content[end_idx:]
    
    with open("/Users/rys/LiberaLabs/index.html", "w") as f:
        f.write(new_content)
    print("Replaced roadmap overlap successfully.")
else:
    print("Could not find the desktop timeline section.")
