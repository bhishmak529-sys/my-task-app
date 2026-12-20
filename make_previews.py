import os

os.makedirs("screenshots", exist_ok=True)


def make_board_svg():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" width="960" height="540">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#262626" flood-opacity="0.06"/>
    </filter>
  </defs>

  <!-- Canvas Background -->
  <rect width="960" height="540" fill="#ECEAE4" rx="14"/>

  <!-- Top Header Card -->
  <rect x="20" y="18" width="920" height="74" rx="12" fill="#FFFFFF" stroke="#8B9FA0" stroke-opacity="0.35" filter="url(#shadow)"/>
  <circle cx="58" cy="55" r="22" fill="#5E716A" stroke="#8B9FA0" stroke-width="2.5"/>
  <text x="58" y="61" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="700">TE</text>

  <text x="92" y="49" fill="#373737" font-family="Georgia, serif" font-size="21" font-weight="700">TaskPro Elite</text>
  <text x="92" y="71" fill="#64748B" font-family="system-ui, sans-serif" font-size="11.5">Welcome back, <tspan fill="#5E716A" font-weight="700">Bhishmak</tspan>!</text>

  <!-- XP Pill -->
  <rect x="234" y="57" width="110" height="20" rx="10" fill="#DCCFBA" stroke="#A0785D" stroke-width="1"/>
  <text x="289" y="70.5" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700">Elite (320 XP)</text>

  <!-- Header Navigation Buttons -->
  <g font-family="system-ui, sans-serif" font-size="11" font-weight="600" text-anchor="middle">
    <rect x="404" y="41" width="72" height="28" rx="6" fill="#FFFFFF" stroke="#8B9FA0"/>
    <text x="440" y="59" fill="#373737">Calendar</text>

    <rect x="483" y="41" width="66" height="28" rx="6" fill="#FFFFFF" stroke="#8B9FA0"/>
    <text x="516" y="59" fill="#373737">Activity</text>

    <rect x="556" y="41" width="50" height="28" rx="6" fill="#5E716A"/>
    <text x="581" y="59" fill="#FFFFFF">CSV</text>

    <rect x="613" y="41" width="50" height="28" rx="6" fill="#A0785D"/>
    <text x="638" y="59" fill="#FFFFFF">PDF</text>

    <rect x="670" y="41" width="82" height="28" rx="6" fill="#FFFFFF" stroke="#8B9FA0"/>
    <text x="711" y="59" fill="#373737">Dashboard</text>

    <rect x="759" y="41" width="56" height="28" rx="6" fill="#FFFFFF" stroke="#8B9FA0"/>
    <text x="787" y="59" fill="#373737">Dark</text>

    <rect x="822" y="41" width="100" height="28" rx="6" fill="#FFFFFF" stroke="#8B9FA0"/>
    <text x="872" y="59" fill="#373737">Leaderboard</text>
  </g>

  <!-- Overall Progress Card -->
  <rect x="20" y="104" width="920" height="56" rx="12" fill="#FFFFFF" stroke="#8B9FA0" stroke-opacity="0.35" filter="url(#shadow)"/>
  <text x="38" y="126" fill="#373737" font-family="Georgia, serif" font-size="13.5" font-weight="700">Overall Board Progress</text>
  <text x="922" y="126" text-anchor="end" fill="#5E716A" font-family="system-ui, sans-serif" font-size="13" font-weight="700">75% Completed</text>
  <rect x="38" y="137" width="884" height="10" rx="5" fill="#DCCFBA"/>
  <rect x="38" y="137" width="663" height="10" rx="5" fill="#5E716A"/>

  <!-- Quick Add Task Bar -->
  <rect x="20" y="172" width="920" height="54" rx="12" fill="#FFFFFF" stroke="#8B9FA0" stroke-opacity="0.5"/>
  <rect x="36" y="184" width="408" height="30" rx="7" fill="#FFFFFF" stroke="#8B9FA0"/>
  <text x="48" y="203" fill="#94A3B8" font-family="system-ui, sans-serif" font-size="12">What needs to be done?</text>

  <rect x="454" y="184" width="114" height="30" rx="7" fill="#FFFFFF" stroke="#8B9FA0"/>
  <text x="466" y="203" fill="#5E716A" font-family="system-ui, sans-serif" font-size="11.5">24 Dec 2026</text>

  <rect x="578" y="184" width="98" height="30" rx="7" fill="#FFFFFF" stroke="#8B9FA0"/>
  <text x="592" y="203" fill="#373737" font-family="system-ui, sans-serif" font-size="11.5">Work</text>

  <rect x="686" y="184" width="96" height="30" rx="7" fill="#FFFFFF" stroke="#8B9FA0"/>
  <text x="700" y="203" fill="#373737" font-family="system-ui, sans-serif" font-size="11.5">Medium</text>

  <rect x="792" y="184" width="132" height="30" rx="7" fill="#A0785D"/>
  <text x="858" y="203" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="11.5" font-weight="700">+ Add to Backlog</text>

  <!-- 4 Kanban Columns -->
  <!-- Column 1: Backlog -->
  <rect x="20" y="240" width="220" height="280" rx="12" fill="#DCCFBA"/>
  <text x="34" y="266" fill="#5E716A" font-family="system-ui, sans-serif" font-size="13.5" font-weight="700">Backlog</text>
  <rect x="202" y="251" width="24" height="20" rx="10" fill="#FFFFFF"/>
  <text x="214" y="265" text-anchor="middle" fill="#5E716A" font-family="system-ui, sans-serif" font-size="11" font-weight="700">1</text>
  <line x1="34" y1="278" x2="226" y2="278" stroke="#8B9FA0" stroke-width="1.5"/>

  <g filter="url(#shadow)">
    <rect x="32" y="292" width="196" height="114" rx="8" fill="#FFFFFF"/>
    <rect x="32" y="292" width="5" height="114" rx="2" fill="#5E716A"/>
    <rect x="46" y="304" width="42" height="18" rx="4" fill="#ECEAE4" stroke="#8B9FA0" stroke-width="0.8"/>
    <text x="67" y="316" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">WORK</text>
    <rect x="93" y="304" width="52" height="18" rx="4" fill="#8B9FA0"/>
    <text x="119" y="316" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">MEDIUM</text>
    <text x="46" y="346" fill="#373737" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700">API Docs &amp; README</text>
    <text x="46" y="363" fill="#5E716A" font-family="system-ui, sans-serif" font-size="10.5">Due: 26 Dec 2026</text>
    <rect x="46" y="376" width="38" height="20" rx="4" fill="none" stroke="#8B9FA0"/>
    <text x="65" y="389.5" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="10" font-weight="600">Edit</text>
    <rect x="160" y="376" width="56" height="20" rx="4" fill="#8B9FA0"/>
    <text x="188" y="389.5" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="10" font-weight="600">Move &gt;</text>
  </g>

  <!-- Column 2: To Do -->
  <rect x="253" y="240" width="220" height="280" rx="12" fill="#DCCFBA"/>
  <text x="267" y="266" fill="#5E716A" font-family="system-ui, sans-serif" font-size="13.5" font-weight="700">To Do</text>
  <rect x="435" y="251" width="24" height="20" rx="10" fill="#FFFFFF"/>
  <text x="447" y="265" text-anchor="middle" fill="#5E716A" font-family="system-ui, sans-serif" font-size="11" font-weight="700">1</text>
  <line x1="267" y1="278" x2="459" y2="278" stroke="#8B9FA0" stroke-width="1.5"/>

  <g filter="url(#shadow)">
    <rect x="265" y="292" width="196" height="122" rx="8" fill="#FAE8E3"/>
    <rect x="265" y="292" width="5" height="122" rx="2" fill="#A0785D"/>
    <rect x="279" y="304" width="52" height="18" rx="4" fill="#A0785D"/>
    <text x="305" y="316" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">HIGH</text>
    <rect x="336" y="304" width="66" height="18" rx="4" fill="#B91C1C"/>
    <text x="369" y="316" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">OVERDUE</text>
    <text x="279" y="346" fill="#373737" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700">Deploy Render Build</text>
    <text x="279" y="363" fill="#A0785D" font-family="system-ui, sans-serif" font-size="10.5" font-weight="600">Due: 18 Dec 2026</text>
    <rect x="279" y="382" width="38" height="20" rx="4" fill="none" stroke="#8B9FA0"/>
    <text x="298" y="395.5" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="10" font-weight="600">Edit</text>
    <rect x="393" y="382" width="56" height="20" rx="4" fill="#8B9FA0"/>
    <text x="421" y="395.5" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="10" font-weight="600">Move &gt;</text>
  </g>

  <!-- Column 3: In Progress -->
  <rect x="486" y="240" width="220" height="280" rx="12" fill="#DCCFBA"/>
  <text x="500" y="266" fill="#5E716A" font-family="system-ui, sans-serif" font-size="13.5" font-weight="700">In Progress</text>
  <rect x="668" y="251" width="24" height="20" rx="10" fill="#FFFFFF"/>
  <text x="680" y="265" text-anchor="middle" fill="#5E716A" font-family="system-ui, sans-serif" font-size="11" font-weight="700">1</text>
  <line x1="500" y1="278" x2="692" y2="278" stroke="#8B9FA0" stroke-width="1.5"/>

  <g filter="url(#shadow)">
    <rect x="498" y="292" width="196" height="122" rx="8" fill="#FFFFFF"/>
    <rect x="498" y="292" width="5" height="122" rx="2" fill="#5E716A"/>
    <rect x="512" y="304" width="42" height="18" rx="4" fill="#ECEAE4" stroke="#8B9FA0" stroke-width="0.8"/>
    <text x="533" y="316" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">WORK</text>
    <rect x="559" y="304" width="52" height="18" rx="4" fill="#A0785D"/>
    <text x="585" y="316" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">SHARED</text>
    <text x="512" y="346" fill="#373737" font-family="system-ui, sans-serif" font-size="12.5" font-weight="700">Socket.IO Live Chat</text>
    <text x="512" y="363" fill="#5E716A" font-family="system-ui, sans-serif" font-size="10.5">3 Comments  |  2 Files</text>
    <rect x="512" y="382" width="38" height="20" rx="4" fill="none" stroke="#8B9FA0"/>
    <text x="531" y="395.5" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="10" font-weight="600">Edit</text>
    <rect x="626" y="382" width="56" height="20" rx="4" fill="#5E716A"/>
    <text x="654" y="395.5" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="10" font-weight="600">Finish</text>
  </g>

  <!-- Column 4: Done -->
  <rect x="719" y="240" width="220" height="280" rx="12" fill="#DCCFBA"/>
  <text x="733" y="266" fill="#5E716A" font-family="system-ui, sans-serif" font-size="13.5" font-weight="700">Done</text>
  <rect x="853" y="251" width="24" height="20" rx="10" fill="#FFFFFF"/>
  <text x="865" y="265" text-anchor="middle" fill="#5E716A" font-family="system-ui, sans-serif" font-size="11" font-weight="700">3</text>
  <rect x="883" y="251" width="44" height="20" rx="5" fill="#A0785D"/>
  <text x="905" y="264.5" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="10" font-weight="700">Clear</text>
  <line x1="733" y1="278" x2="925" y2="278" stroke="#8B9FA0" stroke-width="1.5"/>

  <g filter="url(#shadow)">
    <rect x="731" y="292" width="196" height="92" rx="8" fill="#FFFFFF"/>
    <rect x="731" y="292" width="5" height="92" rx="2" fill="#5E716A"/>
    <rect x="745" y="304" width="60" height="18" rx="4" fill="#ECEAE4" stroke="#8B9FA0" stroke-width="0.8"/>
    <text x="775" y="316" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">SECURITY</text>
    <text x="745" y="346" fill="#8B9FA0" text-decoration="line-through" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600">CSRF &amp; XSS Hardening</text>
    <text x="745" y="366" fill="#1F7A5A" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700">+10 XP Awarded</text>
  </g>

  <g filter="url(#shadow)">
    <rect x="731" y="396" width="196" height="92" rx="8" fill="#FFFFFF"/>
    <rect x="731" y="396" width="5" height="92" rx="2" fill="#5E716A"/>
    <rect x="745" y="408" width="64" height="18" rx="4" fill="#ECEAE4" stroke="#8B9FA0" stroke-width="0.8"/>
    <text x="777" y="420" text-anchor="middle" fill="#373737" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">FEATURE</text>
    <text x="745" y="450" fill="#8B9FA0" text-decoration="line-through" font-family="system-ui, sans-serif" font-size="12.5" font-weight="600">Top 10 XP Leaderboard</text>
    <text x="745" y="470" fill="#1F7A5A" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700">+10 XP Awarded</text>
  </g>
</svg>'''


def make_dashboard_svg():
    # Generate realistic 120-day heatmap grid (18 cols x 7 rows)
    palette = ["#1F2633", "#0E4429", "#006D32", "#26A641", "#39D353"]
    pattern = [
        0, 1, 2, 0, 3, 1, 0, 2, 4, 3, 1, 0, 2, 2, 3, 4, 2, 1,
        1, 0, 3, 2, 1, 4, 2, 0, 1, 3, 2, 1, 0, 3, 4, 2, 3, 2,
        2, 3, 1, 0, 2, 2, 3, 1, 0, 2, 4, 3, 2, 1, 2, 3, 4, 3,
        0, 2, 4, 3, 1, 0, 1, 3, 2, 4, 3, 2, 1, 0, 2, 3, 2, 4,
        1, 1, 0, 2, 3, 2, 4, 2, 1, 0, 2, 3, 4, 3, 1, 2, 3, 2,
        3, 2, 1, 0, 1, 3, 2, 4, 3, 1, 0, 2, 3, 2, 4, 1, 2, 3,
        0, 1, 2, 3, 0, 1, 2, 1, 3, 4, 2, 1, 0, 2, 3, 4, 3, 4,
    ]
    cells = []
    idx = 0
    for r in range(7):
        for c in range(18):
            lvl = pattern[idx % len(pattern)]
            idx += 1
            x = 40 + c * 22
            y = 194 + r * 17
            cells.append(f'<rect x="{x}" y="{y}" width="14" height="13" rx="3" fill="{palette[lvl]}"/>')
    heatmap_cells = "\n    ".join(cells)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" width="960" height="540">
  <rect width="960" height="540" fill="#0C0E12" rx="14"/>

  <!-- Header -->
  <text x="24" y="42" fill="#EADBCC" font-family="system-ui, sans-serif" font-size="22" font-weight="800">Productivity Dashboard</text>
  <text x="24" y="61" fill="#9FB2BD" font-family="system-ui, sans-serif" font-size="12">Consistency matrix, streak telemetry &amp; workspace analytics</text>
  <rect x="786" y="24" width="150" height="32" rx="8" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.25"/>
  <text x="861" y="44" text-anchor="middle" fill="#EADBCC" font-family="system-ui, sans-serif" font-size="11.5" font-weight="700">&lt;- Back to Workspace</text>

  <!-- 4 Metric Cards -->
  <g font-family="system-ui, sans-serif">
    <rect x="20" y="76" width="220" height="66" rx="12" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
    <rect x="34" y="91" width="36" height="36" rx="9" fill="#BFA054" fill-opacity="0.16"/>
    <text x="52" y="114" text-anchor="middle" fill="#BFA054" font-size="14" font-weight="800">ST</text>
    <text x="82" y="106" fill="#EADBCC" font-size="18" font-weight="800">12 Days</text>
    <text x="82" y="124" fill="#9FB2BD" font-size="10.5" font-weight="700">CURRENT STREAK</text>

    <rect x="253" y="76" width="220" height="66" rx="12" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
    <rect x="267" y="91" width="36" height="36" rx="9" fill="#BFA054" fill-opacity="0.16"/>
    <text x="285" y="114" text-anchor="middle" fill="#BFA054" font-size="14" font-weight="800">MX</text>
    <text x="315" y="106" fill="#EADBCC" font-size="18" font-weight="800">21 Days</text>
    <text x="315" y="124" fill="#9FB2BD" font-size="10.5" font-weight="700">LONGEST STREAK</text>

    <rect x="486" y="76" width="220" height="66" rx="12" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
    <rect x="500" y="91" width="36" height="36" rx="9" fill="#BFA054" fill-opacity="0.16"/>
    <text x="518" y="114" text-anchor="middle" fill="#BFA054" font-size="14" font-weight="800">AC</text>
    <text x="548" y="106" fill="#EADBCC" font-size="18" font-weight="800">48 Days</text>
    <text x="548" y="124" fill="#9FB2BD" font-size="10.5" font-weight="700">ACTIVE DAYS</text>

    <rect x="719" y="76" width="220" height="66" rx="12" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
    <rect x="733" y="91" width="36" height="36" rx="9" fill="#BFA054" fill-opacity="0.16"/>
    <text x="751" y="114" text-anchor="middle" fill="#BFA054" font-size="14" font-weight="800">TK</text>
    <text x="781" y="106" fill="#EADBCC" font-size="18" font-weight="800">24 Tasks</text>
    <text x="781" y="124" fill="#9FB2BD" font-size="10.5" font-weight="700">TOTAL WORKSPACE</text>
  </g>

  <!-- 120-Day Heatmap Card -->
  <rect x="20" y="156" width="920" height="172" rx="14" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
  <text x="40" y="182" fill="#EADBCC" font-family="system-ui, sans-serif" font-size="14.5" font-weight="800">Activity Heatmap (Last 120 Days)</text>

  <!-- Legend -->
  <g font-family="system-ui, sans-serif" font-size="10.5" fill="#9FB2BD">
    <text x="756" y="181">Less</text>
    <rect x="786" y="172" width="11" height="11" rx="2" fill="#1F2633"/>
    <rect x="802" y="172" width="11" height="11" rx="2" fill="#0E4429"/>
    <rect x="818" y="172" width="11" height="11" rx="2" fill="#006D32"/>
    <rect x="834" y="172" width="11" height="11" rx="2" fill="#26A641"/>
    <rect x="850" y="172" width="11" height="11" rx="2" fill="#39D353"/>
    <text x="868" y="181">More</text>
  </g>

  <!-- Heatmap Grid -->
  <g>
    {heatmap_cells}
  </g>

  <!-- Right Side Velocity Breakdown inside Heatmap Card -->
  <line x1="464" y1="194" x2="464" y2="312" stroke="#9FB2BD" stroke-opacity="0.18"/>
  <g font-family="system-ui, sans-serif">
    <text x="486" y="208" fill="#EADBCC" font-size="13" font-weight="700">Consistency Telemetry</text>

    <text x="486" y="232" fill="#9FB2BD" font-size="11.5">Completion Rate</text>
    <text x="916" y="232" text-anchor="end" fill="#39D353" font-size="11.5" font-weight="700">78%</text>
    <rect x="486" y="239" width="430" height="8" rx="4" fill="#1F2633"/>
    <rect x="486" y="239" width="335" height="8" rx="4" fill="#26A641"/>

    <text x="486" y="268" fill="#9FB2BD" font-size="11.5">On-Time Delivery</text>
    <text x="916" y="268" text-anchor="end" fill="#6366F1" font-size="11.5" font-weight="700">86%</text>
    <rect x="486" y="275" width="430" height="8" rx="4" fill="#1F2633"/>
    <rect x="486" y="275" width="370" height="8" rx="4" fill="#6366F1"/>

    <text x="486" y="304" fill="#9FB2BD" font-size="11.5">Legend Rank Progress (320 / 500 XP)</text>
    <text x="916" y="304" text-anchor="end" fill="#BFA054" font-size="11.5" font-weight="700">64%</text>
    <rect x="486" y="311" width="430" height="8" rx="4" fill="#1F2633"/>
    <rect x="486" y="311" width="275" height="8" rx="4" fill="#BFA054"/>
  </g>

  <!-- 3 Bottom Charts -->
  <!-- Chart 1: Status Donut -->
  <rect x="20" y="342" width="298" height="178" rx="14" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
  <text x="38" y="368" fill="#EADBCC" font-family="system-ui, sans-serif" font-size="13.5" font-weight="800">Task Status Breakdown</text>
  <circle cx="110" cy="442" r="44" fill="none" stroke="#10B981" stroke-width="16" stroke-dasharray="152 277"/>
  <circle cx="110" cy="442" r="44" fill="none" stroke="#F59E0B" stroke-width="16" stroke-dasharray="55 277" stroke-dashoffset="-152"/>
  <circle cx="110" cy="442" r="44" fill="none" stroke="#6366F1" stroke-width="16" stroke-dasharray="42 277" stroke-dashoffset="-207"/>
  <circle cx="110" cy="442" r="44" fill="none" stroke="#64748B" stroke-width="16" stroke-dasharray="28 277" stroke-dashoffset="-249"/>
  <g font-family="system-ui, sans-serif" font-size="11" fill="#CBD5E1">
    <rect x="184" y="408" width="10" height="10" rx="2" fill="#10B981"/><text x="200" y="417">Done (55%)</text>
    <rect x="184" y="428" width="10" height="10" rx="2" fill="#F59E0B"/><text x="200" y="437">In Progress (20%)</text>
    <rect x="184" y="448" width="10" height="10" rx="2" fill="#6366F1"/><text x="200" y="457">To Do (15%)</text>
    <rect x="184" y="468" width="10" height="10" rx="2" fill="#64748B"/><text x="200" y="477">Backlog (10%)</text>
  </g>

  <!-- Chart 2: Priority Bar Chart -->
  <rect x="331" y="342" width="298" height="178" rx="14" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
  <text x="349" y="368" fill="#EADBCC" font-family="system-ui, sans-serif" font-size="13.5" font-weight="800">Priority Distribution</text>
  <line x1="360" y1="484" x2="604" y2="484" stroke="#9FB2BD" stroke-opacity="0.2"/>
  <rect x="388" y="410" width="44" height="74" rx="6" fill="#EF4444"/>
  <rect x="460" y="388" width="44" height="96" rx="6" fill="#F59E0B"/>
  <rect x="532" y="432" width="44" height="52" rx="6" fill="#10B981"/>
  <g font-family="system-ui, sans-serif" font-size="11" fill="#CBD5E1" text-anchor="middle">
    <text x="410" y="502">High</text>
    <text x="482" y="502">Medium</text>
    <text x="554" y="502">Low</text>
  </g>

  <!-- Chart 3: Category Pie -->
  <rect x="642" y="342" width="298" height="178" rx="14" fill="#15181E" stroke="#9FB2BD" stroke-opacity="0.18"/>
  <text x="660" y="368" fill="#EADBCC" font-family="system-ui, sans-serif" font-size="13.5" font-weight="800">Category Allocation</text>
  <circle cx="732" cy="442" r="44" fill="none" stroke="#8B5CF6" stroke-width="22" stroke-dasharray="140 277"/>
  <circle cx="732" cy="442" r="44" fill="none" stroke="#38BDF8" stroke-width="22" stroke-dasharray="85 277" stroke-dashoffset="-140"/>
  <circle cx="732" cy="442" r="44" fill="none" stroke="#F43F5E" stroke-width="22" stroke-dasharray="52 277" stroke-dashoffset="-225"/>
  <g font-family="system-ui, sans-serif" font-size="11" fill="#CBD5E1">
    <rect x="808" y="418" width="10" height="10" rx="2" fill="#8B5CF6"/><text x="824" y="427">Work (50%)</text>
    <rect x="808" y="440" width="10" height="10" rx="2" fill="#38BDF8"/><text x="824" y="449">Personal (31%)</text>
    <rect x="808" y="462" width="10" height="10" rx="2" fill="#F43F5E"/><text x="824" y="471">Urgent (19%)</text>
  </g>
</svg>'''


def make_calendar_svg():
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    day_headers = []
    for i, d in enumerate(days):
        x = 39 + i * 126
        day_headers.append(
            f'<rect x="{x}" y="114" width="126" height="28" fill="#151D2F" stroke="#FFFFFF" stroke-opacity="0.08"/>'
            f'<text x="{x + 63}" y="132" text-anchor="middle" fill="#9CA3AF" font-family="system-ui, sans-serif" font-size="11" font-weight="700">{d}</text>'
        )

    events = {
        3: ("CSRF Audit (Done)", "#10B981"),
        7: ("Sprint Plan (To Do)", "#6366F1"),
        11: ("Render Deploy (High)", "#EF4444"),
        15: ("Leaderboard (Done)", "#10B981"),
        19: ("Socket Rooms (Done)", "#10B981"),
        20: ("OAuth Review (High)", "#EF4444"),
        24: ("API Docs (Backlog)", "#6366F1"),
        28: ("PDF Export (To Do)", "#6366F1"),
    }

    grid_cells = []
    day_num = 1
    for r in range(5):
        for c in range(7):
            x = 39 + c * 126
            y = 142 + r * 72
            is_today = (day_num == 20)
            fill = "#1E2547" if is_today else "#111827"
            grid_cells.append(f'<rect x="{x}" y="{y}" width="126" height="72" fill="{fill}" stroke="#FFFFFF" stroke-opacity="0.08"/>')
            if day_num <= 31:
                num_color = "#818CF8" if is_today else "#CBD5E1"
                grid_cells.append(
                    f'<text x="{x + 114}" y="{y + 18}" text-anchor="end" fill="{num_color}" font-family="system-ui, sans-serif" font-size="11" font-weight="700">{day_num}</text>'
                )
                if day_num in events:
                    label, color = events[day_num]
                    grid_cells.append(
                        f'<rect x="{x + 6}" y="{y + 28}" width="114" height="22" rx="5" fill="{color}"/>'
                        f'<text x="{x + 12}" y="{y + 42.5}" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700">{label}</text>'
                    )
            day_num += 1

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" width="960" height="540">
  <rect width="960" height="540" fill="#0B0F19" rx="14"/>
  <rect x="20" y="18" width="920" height="504" rx="14" fill="#111827" stroke="#FFFFFF" stroke-opacity="0.08"/>

  <!-- Header -->
  <text x="40" y="54" fill="#F3F4F6" font-family="system-ui, sans-serif" font-size="20" font-weight="700">Schedule &amp; Milestones</text>
  <rect x="772" y="34" width="148" height="32" rx="8" fill="#1F2937" stroke="#FFFFFF" stroke-opacity="0.1"/>
  <text x="846" y="54" text-anchor="middle" fill="#F3F4F6" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600">&lt;- Back to Workspace</text>

  <!-- FullCalendar Toolbar -->
  <g font-family="system-ui, sans-serif" font-size="11.5" font-weight="600" text-anchor="middle">
    <rect x="39" y="76" width="32" height="26" rx="5" fill="#1F2937" stroke="#FFFFFF" stroke-opacity="0.1"/>
    <text x="55" y="93" fill="#F3F4F6">&lt;</text>
    <rect x="75" y="76" width="32" height="26" rx="5" fill="#1F2937" stroke="#FFFFFF" stroke-opacity="0.1"/>
    <text x="91" y="93" fill="#F3F4F6">&gt;</text>
    <rect x="115" y="76" width="58" height="26" rx="5" fill="#1F2937" stroke="#FFFFFF" stroke-opacity="0.1"/>
    <text x="144" y="93" fill="#F3F4F6">today</text>

    <text x="480" y="94" fill="#F3F4F6" font-size="16" font-weight="700">December 2026</text>

    <rect x="744" y="76" width="58" height="26" rx="5" fill="#6366F1"/>
    <text x="773" y="93" fill="#FFFFFF">month</text>
    <rect x="806" y="76" width="54" height="26" rx="5" fill="#1F2937" stroke="#FFFFFF" stroke-opacity="0.1"/>
    <text x="833" y="93" fill="#F3F4F6">week</text>
    <rect x="864" y="76" width="56" height="26" rx="5" fill="#1F2937" stroke="#FFFFFF" stroke-opacity="0.1"/>
    <text x="892" y="93" fill="#F3F4F6">list</text>
  </g>

  <!-- Calendar Grid -->
  {"".join(day_headers)}
  {"".join(grid_cells)}
</svg>'''


def make_chat_svg():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" width="960" height="540">
  <defs>
    <linearGradient id="mineGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#D97706"/>
      <stop offset="100%" stop-color="#EA580C"/>
    </linearGradient>
    <linearGradient id="sendGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F59E0B"/>
      <stop offset="100%" stop-color="#EA580C"/>
    </linearGradient>
  </defs>

  <!-- Background -->
  <rect width="960" height="540" fill="#5C473D" rx="14"/>

  <!-- Glass Header -->
  <rect x="0" y="0" width="960" height="66" rx="14" fill="#281E19" fill-opacity="0.72"/>
  <rect x="0" y="50" width="960" height="16" fill="#281E19" fill-opacity="0.72"/>
  <circle cx="38" cy="33" r="6" fill="#10B981"/>
  <circle cx="38" cy="33" r="11" fill="#10B981" fill-opacity="0.22"/>
  <text x="58" y="39" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="17" font-weight="700">Socket.IO Live Chat &amp; Room Sync</text>

  <rect x="796" y="18" width="136" height="30" rx="8" fill="#FFFFFF" fill-opacity="0.12" stroke="#FFFFFF" stroke-opacity="0.15"/>
  <text x="864" y="37" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="12" font-weight="600">&lt;- Back to Board</text>

  <!-- Message 1 (Collaborator) -->
  <rect x="110" y="96" width="420" height="68" rx="16" fill="#281914" fill-opacity="0.65" stroke="#FFFFFF" stroke-opacity="0.1"/>
  <text x="130" y="118" fill="#FBBF24" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700">COLLABORATOR</text>
  <text x="130" y="142" fill="#F8FAFC" font-family="system-ui, sans-serif" font-size="13.5">Moved CSRF security audit to Done. XP updated!</text>
  <text x="116" y="180" fill="#D6D3D1" font-family="system-ui, sans-serif" font-size="10">06:12 PM</text>

  <!-- Message 2 (You) -->
  <rect x="420" y="192" width="430" height="68" rx="16" fill="url(#mineGrad)"/>
  <text x="440" y="214" fill="#FFFFFF" fill-opacity="0.85" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700">YOU</text>
  <text x="440" y="238" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="13.5">Saw the live toast instantly without refreshing the board.</text>
  <text x="844" y="276" text-anchor="end" fill="#D6D3D1" font-family="system-ui, sans-serif" font-size="10">06:13 PM</text>

  <!-- Message 3 (Collaborator) -->
  <rect x="110" y="290" width="445" height="68" rx="16" fill="#281914" fill-opacity="0.65" stroke="#FFFFFF" stroke-opacity="0.1"/>
  <text x="130" y="312" fill="#FBBF24" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700">COLLABORATOR</text>
  <text x="130" y="336" fill="#F8FAFC" font-family="system-ui, sans-serif" font-size="13.5">Uploaded the Render deployment checklist PDF to files.</text>
  <text x="116" y="374" fill="#D6D3D1" font-family="system-ui, sans-serif" font-size="10">06:15 PM</text>

  <!-- Message 4 (You) -->
  <rect x="510" y="384" width="340" height="58" rx="16" fill="url(#mineGrad)"/>
  <text x="530" y="405" fill="#FFFFFF" fill-opacity="0.85" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700">YOU</text>
  <text x="530" y="427" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="13.5">Awesome! Joining the Top 10 Leaderboard now.</text>

  <!-- Input Area -->
  <rect x="110" y="464" width="740" height="52" rx="26" fill="#281E19" fill-opacity="0.72" stroke="#F59E0B" stroke-opacity="0.5"/>
  <text x="138" y="495" fill="#A8A29E" font-family="system-ui, sans-serif" font-size="13.5">Type your message here...</text>
  <circle cx="822" cy="490" r="19" fill="url(#sendGrad)"/>
  <polygon points="817,482 831,490 817,498 820,490" fill="#FFFFFF"/>
</svg>'''


files = {
    "screenshots/board-preview.svg": make_board_svg(),
    "screenshots/dashboard-preview.svg": make_dashboard_svg(),
    "screenshots/calendar-preview.svg": make_calendar_svg(),
    "screenshots/chat-preview.svg": make_chat_svg(),
}

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created: {path}")
