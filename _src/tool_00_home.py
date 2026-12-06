# Home / hub page
import importlib.util, glob, os

EXTRA_CSS = r'''<style>
.hero{position:relative;padding:36px 24px 0;margin:20px 0 0;border-radius:10px;background:linear-gradient(180deg,var(--hero-sky) 0%,var(--hero-sky2) 75%);overflow:hidden}
.hero-in{max-width:900px;margin:0 auto;position:relative;z-index:1}
.brand{font-family:var(--display);font-weight:800;font-size:1.05rem;letter-spacing:.04em;color:var(--hero-ink)}
.hero h1{font-family:var(--display);font-weight:800;font-size:clamp(2.2rem,6vw,3.6rem);line-height:1.03;margin:.5rem 0 .6rem;color:var(--hero-ink);text-wrap:balance;max-width:16ch}
.hero .lede{max-width:52ch;margin:0;color:var(--hero-ink);opacity:.85;font-size:1.1rem}
.hero .cta{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0 0}
.hero .cta a{font-weight:700;text-decoration:none;padding:11px 16px;border-radius:6px}
.hero .cta .p{background:var(--tag);color:var(--tag-ink)}
.hero .cta .s{background:var(--surface);color:var(--fg);border:1px solid var(--line)}
.hero svg.land{display:block;width:100%;height:auto;margin-top:18px}
.home h2{font-family:var(--display);font-size:1.4rem;margin:2.2rem 0 .9rem}
.feat{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.feat li{min-width:0}
.feat a{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:center;background:var(--tag);color:var(--tag-ink);text-decoration:none;padding:20px;border-radius:8px;height:100%}
.feat a:hover,.feat a:focus-visible{filter:brightness(1.07);outline:2px solid var(--fg);outline-offset:2px}
.feat .ic{width:68px;height:68px;border-radius:10px;background:rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center}
.feat .ic svg{width:44px;height:44px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.feat strong{display:block;font-family:var(--display);font-size:1.25rem;line-height:1.2}
.feat span{font-size:.95rem;opacity:.88}
.tools{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.tools li{min-width:0}
.tools a{display:flex;gap:14px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:16px;color:inherit;text-decoration:none;height:100%}
.tools a:hover,.tools a:focus-visible{border-color:var(--tag);outline:none}
.tools .ic{flex:0 0 48px;height:48px;border-radius:8px;background:var(--gearbg);color:var(--accent);display:flex;align-items:center;justify-content:center}
.tools .ic svg{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.tools .cat{text-transform:uppercase;letter-spacing:.1em;font-size:.7rem;font-weight:700;color:var(--tag)}
.tools strong{display:block;font-family:var(--display);font-size:1.08rem;margin:.1rem 0 .25rem}
.tools span{color:var(--muted);font-size:.92rem}
.home .gear{margin-top:2.4rem}
.about{max-width:65ch;margin-top:2.5rem}
.about p{margin:0 0 1rem}
</style>'''

HERO_SVG = '''<svg class="land" viewBox="0 0 1200 220" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<circle cx="980" cy="70" r="46" fill="var(--hero-sun)"/>
<path d="M0 150 C180 95 330 120 470 135 C640 155 760 90 930 105 C1060 115 1140 130 1200 120 V220 H0Z" fill="var(--hill1)"/>
<path d="M0 185 C200 150 380 170 560 175 C760 182 900 150 1200 165 V220 H0Z" fill="var(--hill2)"/>
<g transform="translate(250 112)"><path d="M0 46 V20 L24 0 L48 20 V46Z" fill="var(--barn)"/><path d="M18 46 V30 H30 V46" fill="var(--barn-door)"/><path d="M-3 21 L24 -3 L51 21" fill="none" stroke="var(--barn-door)" stroke-width="3"/></g>
<g transform="translate(320 120)"><rect x="0" y="0" width="12" height="38" rx="2" fill="var(--barn-door)"/><path d="M-2 0 a8 8 0 0 1 16 0" fill="var(--barn-door)"/></g>
<g fill="var(--bale)"><circle cx="700" cy="158" r="13"/><circle cx="732" cy="160" r="13"/><circle cx="716" cy="140" r="13"/></g>
<path d="M0 205 H1200" stroke="var(--fence)" stroke-width="3"/><g stroke="var(--fence)" stroke-width="4">''' + ''.join(f'<path d="M{x} 192 V214"/>' for x in range(40,1200,90)) + '''</g>
</svg>'''

TOOL_ICONS={
 'winter-hay-calculator':'<circle cx="11" cy="20" r="6"/><circle cx="21" cy="20" r="6"/><circle cx="16" cy="11" r="6"/>',
 'pasture-stocking-rate-calculator':'<path d="M6 20h18l2-6H9z"/><path d="M8 20v5M22 20v5"/><path d="M26 14l3-3"/><path d="M4 28h24"/>',
 'fence-calculator':'<path d="M6 6v22M16 6v22M26 6v22"/><path d="M4 12h24M4 20h24"/>',
 'chicken-cost-calculator':'<ellipse cx="16" cy="18" rx="7" ry="9"/><path d="M13 12h6"/>',
 'chicken-coop-size-calculator':'<path d="M5 15l11-9 11 9"/><path d="M8 13v13h16V13"/><path d="M14 26v-6h4v6"/>',
 'deer-meat-yield-calculator':'<path d="M11 4v5l-3 3M11 9l3-3M21 4v5l3 3M21 9l-3-3"/><path d="M10 13h12l-2 9-4 4-4-4z"/>',
 'beef-yield-calculator':'<path d="M6 10l4-3h12l4 3-2 12-8 4-8-4z"/><path d="M12 15h1M19 15h1"/>',
 'brisket-smoking-time-calculator':'<circle cx="16" cy="18" r="9"/><path d="M16 13v5l3 3"/><path d="M12 5c1 1 1 2 0 3M16 4c1 1 1 2 0 3M20 5c1 1 1 2 0 3"/>',
 'firewood-calculator':'<path d="M5 24l22-6M5 18l22 6"/><path d="M16 4c4 4 4 8 0 11-4-3-4-7 0-11z"/>',
 'gravel-dirt-concrete-calculator':'<path d="M4 26l8-12 6 6 4-4 6 10z"/><circle cx="22" cy="8" r="2"/>',
}

FEATURED=[
 ("deer-meat-yield-calculator","How much meat from a deer?","Pounds of venison by weight, cut by cut, plus a yield chart."),
 ("winter-hay-calculator","How much hay for winter?","Bales, tons and cost for horses, cattle, goats and sheep."),
]

TOOLS=[
 ("Livestock & pasture",[
   ("Hay","Winter Hay Calculator","Pounds, tons, bales and cost, with feeder and storage waste built in.","winter-hay-calculator"),
   ("Pasture","Cattle Per Acre Calculator","How many cows, horses, goats or sheep your acres can carry.","pasture-stocking-rate-calculator"),
   ("Fencing","Fencing Calculator","Posts, wire, brace rails, gates and a materials cost.","fence-calculator"),
 ]),
 ("Poultry",[
   ("Costs","Backyard Chicken Cost Calculator","Cost per dozen eggs and when the coop pays for itself.","chicken-cost-calculator"),
   ("Housing","Chicken Coop Size Calculator","Coop floor, run, roost length, nest boxes and ventilation.","chicken-coop-size-calculator"),
 ]),
 ("Hunting, butchering & smoking",[
   ("Deer","Deer Meat Yield Calculator","Pounds of boneless venison and freezer space, cut by cut.","deer-meat-yield-calculator"),
   ("Beef","Half a Cow Calculator","Take-home beef from a whole, half or quarter, and the real cost per pound.","beef-yield-calculator"),
   ("Smoking","Brisket Cooking Time Calculator","Cook time and when to put it on for dinner.","brisket-smoking-time-calculator"),
 ]),
 ("Home, heat & projects",[
   ("Wood heat","Firewood Calculator","Cords for the season by house size, climate, stove and species.","firewood-calculator"),
   ("Grading","Gravel, Dirt & Concrete Calculator","Yards, tons, bags and truckloads with compaction built in.","gravel-dirt-concrete-calculator"),
 ]),
]

PICK_ORDER=['tool_02','tool_01','tool_09','tool_05','tool_07','tool_03','tool_04','tool_08']

def _top_picks():
    here=os.path.dirname(os.path.abspath(__file__)); picks={}
    for f in glob.glob(os.path.join(here,'tool_*.py')):
        key=os.path.basename(f)[:7]
        if key=='tool_00': continue
        spec=importlib.util.spec_from_file_location('m_'+key,f); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        if getattr(m,'GEAR',None): picks[key]=m.GEAR[0]
    return [picks[k] for k in PICK_ORDER if k in picks]

def ico(slug): return f'<svg viewBox="0 0 32 32">{TOOL_ICONS[slug]}</svg>'

def build(page,header,footer,gear,faq_html):
    feat=''.join(f'<li><a href="/{s}/"><div class="ic" aria-hidden="true">{ico(s)}</div><div><strong>{t}</strong><span>{d}</span></div></a></li>' for s,t,d in FEATURED)
    secs=''
    for cat,items in TOOLS:
        lis=''.join(f'<li><a href="/{s}/"><div class="ic" aria-hidden="true">{ico(s)}</div><div><div class="cat">{k}</div><strong>{n}</strong><span>{d}</span></div></a></li>' for k,n,d,s in items)
        secs+=f'<h2>{cat}</h2>\n<ul class="tools">{lis}</ul>\n'
    picks=gear('Gear we actually recommend','The one fix from each calculator that saves the most money or work. Each ties back to a number you can check on its page.',_top_picks())
    body=EXTRA_CSS+f'''
<div class="wrap home">
<section class="hero"><div class="hero-in">
  <div class="brand">Back Forty Tools</div>
  <h1>Calculators for the farm, the barn and the woods</h1>
  <p class="lede">Hay, fencing, firewood, venison, beef and more. Enter what you've got, get a number you can act on. Free, no sign-up.</p>
  <div class="cta"><a class="p" href="/deer-meat-yield-calculator/">Deer meat calculator</a><a class="s" href="#all">All 10 calculators</a></div>
</div>{HERO_SVG}</section>
<h2>Most used right now</h2>
<ul class="feat">{feat}</ul>
<div id="all"></div>
{secs}
{picks}
<section class="about">
  <h2>Why this site exists</h2>
  <p>Most of these answers are buried in university extension PDFs or scattered across forum threads. The math is simple once you have the right numbers for waste, intake and yield. We pulled those numbers from the extension research, built the calculators, and put them on one fast page each.</p>
  <p>Each page recommends the gear that fixes the problem its calculator just showed you. Those are Amazon affiliate links, and they are how the site stays free.</p>
</section>
<footer>Back Forty Tools · Northwest Georgia · Estimates only; your animals, your weather and your wood will vary.</footer>
</div>'''
    page('', 'Back Forty Tools: Free Farm, Livestock and Homestead Calculators','Back Forty Tools','Free calculators for the farm, barn and woods: deer meat yield, winter hay, cattle per acre, fencing, firewood, half a cow, brisket timing and more. No sign-up.',body,None,None,[{"@type":"WebSite","name":"Back Forty Tools","url":"https://backfortytools.com/"}])
    return None
