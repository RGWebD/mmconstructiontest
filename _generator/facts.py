# facts.py for M & M Construction Experts LLC. Sources in notes.md (private).
NAME   = "M & M Construction Experts LLC"
SHORT  = "M&M Construction"
REPO   = "mmconstructiontest"
BASE   = f"https://rgwebd.github.io/{REPO}/"
TYPE   = "GeneralContractor"
TRADE  = "concrete contractor"
KICKER = "Family-owned concrete crew · Clay, Duval & St. Johns"
H1     = "Building the future,|one project at a time."
LEDE   = "Driveways, sidewalks, patios, curbs and concrete flatwork for homes and commercial sites across Northeast Florida. Call or text Mike for a free estimate."
PHONE  = "(904) 738-9246"
EMAIL  = "mmconstructionllc0@gmail.com"
ADDRESS = None
CITY, REGION = "Middleburg", "FL"
AREAS  = ["Clay County", "Duval County", "St. Johns County", "Surrounding Northeast Florida"]
CID    = "5222059954296574012"
GEO    = None
TZ     = "America/New_York"
HOURS  = "24/7"
RATING, RCOUNT = None, None
SAMEAS = ["https://www.facebook.com/profile.php?id=100090325497768"]
OWNER  = None

PALETTE = dict(bg="#131416", ink="#f3f2ef", paper="#e9e7e2", text="#17181a", brand="#2b2d30", accent="#f26a1b", muted="#686b6f")
FONTS   = dict(display="Big Shoulders Display", body="Inter")
LOGO_SVG = '<svg viewBox="0 0 900 486" width="900" height="486" role="img" aria-label="M &amp; M Construction Experts LLC"><image href="img/logo-w.png" width="900" height="486"/></svg>'

HERO    = "p01"
ABOUT_PHOTO = "p08"
GALLERY = ["p20","p05","p04","p07","p10","p14","p16","p17","p18","p19","p11","p12","p15","p21","p09","p03","p02","p06","p13"]

SERVICE_PAGES = False
SERVICES = [
  dict(name="Driveways", slug="driveways", short="New concrete driveways and driveway extensions that give you more usable space and a clean finished look.", photo="p13",
       body=["From a brand-new drive to an extension beside the one you have, we form, pour and finish driveways built for Florida weather and everyday traffic.",
             "We have paired concrete extensions with asphalt millings drives too, so you get more room to park and a clean edge where it matters."],
       includes=["New concrete driveways", "Driveway extensions", "Concrete borders and edges", "Free estimate"]),
  dict(name="Sidewalks", slug="sidewalks", short="Front walks, side paths and sidewalk sections poured straight, smooth and safe to walk.", photo="p03",
       body=["Front walkways, side paths and sidewalk runs along the property line. Each section is formed, poured and finished so it drains, lines up and looks sharp."],
       includes=["Front walkways", "Sidewalk sections", "Ramps and corners", "Residential and commercial"]),
  dict(name="Patios", slug="patios", short="Concrete patios and slabs that turn the backyard into space you actually use.", photo="p02",
       body=["A concrete patio gives you a solid, level place to grill, gather and relax. We can pour new patios or add on next to the pavers and slabs you already have."],
       includes=["New patios", "Patio additions", "Slabs beside pavers", "Clean finished edges"]),
  dict(name="Curbs", slug="curbs", short="Formed concrete curbs for roadways, driveways and landscaped areas.", photo="p06",
       body=["Curbs keep edges crisp and water where it belongs. We form and finish curbing for streets, driveways, patios and landscape beds."],
       includes=["Roadway curbs", "Driveway and patio curbing", "Landscape edging", "Formed and finished on site"]),
  dict(name="Concrete Flatwork", slug="flatwork", short="Slabs, pads and flatwork for residential and commercial projects, plus concrete repair.", photo="p09",
       body=["Slabs, pads and general flatwork for homes, businesses and job sites, including commercial work like our project at Mayport Naval Station.",
             "Need concrete repair? Tell us what you are seeing and we will take a look."],
       includes=["Slabs and pads", "Commercial flatwork", "Concrete repair", "Forming and reinforcing"]),
]
WHY   = [("Free estimates", "Call or text us and we will come look at your project and give you a free estimate."),
         ("Family-owned", "A local, family-owned crew that shows up early and puts in the work every day."),
         ("Homes and businesses", "Residential driveways and patios to commercial flatwork, including work at Mayport Naval Station."),
         ("Pay by card", "We accept all major credit and debit cards for fast, easy checkout.")]
STATS = []
ABOUT = ["M & M Construction Experts specialize in concrete construction: driveways, sidewalks, patios, curbs and concrete flatwork.",
         "We are a family-owned business serving Clay, Duval, St. Johns and the surrounding areas. From early mornings to long days on the jobsite, we are proud of the work we do and thankful for the crew and customers who make it possible.",
         "A quality concrete job starts long before the first truck shows up. We form it up, reinforce it and prep it right, because proper preparation makes all the difference.",
         "If you spot an M&M Construction Experts sign in a yard, you know there is fresh concrete nearby."]
REVIEWS = []
FAQ   = [("Do you offer free estimates?", "Yes. Call or text (904) 738-9246 and we will set up a free estimate for your project."),
         ("What areas do you serve?", "We proudly serve Clay, Duval and St. Johns counties and the surrounding areas of Northeast Florida."),
         ("What kind of concrete work do you do?", "Driveways, sidewalks, patios, curbs, slabs and concrete flatwork, plus concrete repair."),
         ("Do you take commercial jobs?", "Yes. We handle residential and commercial concrete work, including a project at Mayport Naval Station."),
         ("How can I pay?", "We accept all major credit and debit cards."),
         ("Can I text you?", "Yes. Call or text Mike at (904) 738-9246.")]
MARQUEE = ["Driveways", "Sidewalks", "Patios", "Curbs", "Slabs", "Concrete flatwork", "Free estimates"]
FORM_MODE = "preview"
INTRO  = "pour"
PROCESS = [("Free estimate", "Call or text us. We look at the job and give you a free estimate."),
           ("Form it up", "We set the forms to shape the slab, walk or curb."),
           ("Reinforce and prep", "Reinforcement and prep go in before the first truck shows up."),
           ("Pour and finish", "The concrete is poured, finished and left with a clean edge.")]
OLD_SITES = ["mandmconstructionllcfl.com"]

TEL_SMS = "sms:+19047389246"
SIGNATURE_HTML = ""  # set below

SIGNATURE_HTML = '''<section class="sec mm-pour" aria-labelledby="mm-pour-h"><div class="wrap mm-pour-in">
<div class="mm-pour-tx rv"><p class="kicker">Before &amp; after</p><h2 id="mm-pour-h" class="split">Drag the screed.<br>See the finish.</h2>
<p>One real driveway, same spot, before and after our crew: a worn gravel drive turned into a finished driveway framed in new concrete borders.</p>
<ol class="mm-stages" aria-label="How a pour comes together"><li data-at="0"><b>01</b>Form it up</li><li data-at="34"><b>02</b>Reinforce</li><li data-at="62"><b>03</b>Pour</li><li data-at="88"><b>04</b>Finish</li></ol>
<div class="row"><a class="btn mag" href="tel:+19047389246"><span class="lbl">Call (904) 738-9246</span></a><a class="btn btn-ghost" href="sms:+19047389246"><span class="lbl">Text Mike</span></a></div></div>
<div class="mm-ba rv" data-ba style="--x:50%"><img class="mm-ba-before" src="img/b01-800.webp" width="800" height="1109" alt="Gravel driveway before the job" loading="eager" decoding="async">
<div class="mm-ba-after"><img src="img/b02-800.webp" width="800" height="1344" alt="Finished driveway with new concrete borders" loading="eager" decoding="async"></div>
<span class="mm-tag mm-tag-b" aria-hidden="true">Before</span><span class="mm-tag mm-tag-a" aria-hidden="true">After</span>
<span class="mm-screed" aria-hidden="true"><i></i></span>
<input class="mm-range" type="range" min="0" max="100" value="50" aria-label="Slide to compare before and after"></div>
</div></section>
<script>(()=>{const b=document.querySelector('[data-ba]');if(!b)return;const r=b.querySelector('.mm-range'),st=[...document.querySelectorAll('.mm-stages li')];
const set=v=>{v=Math.max(0,Math.min(100,v));b.style.setProperty('--x',v+'%');r.value=v;st.forEach(li=>li.classList.toggle('on',v>=+li.dataset.at))};
r.addEventListener('input',()=>set(+r.value));let drag=false;const mv=e=>{const q=b.getBoundingClientRect();set((e.clientX-q.left)/q.width*100)};
b.addEventListener('pointerdown',e=>{drag=true;b.setPointerCapture(e.pointerId);mv(e)});b.addEventListener('pointermove',e=>{if(drag)mv(e)});b.addEventListener('pointerup',()=>drag=false);
set(50);if(!matchMedia('(prefers-reduced-motion: reduce)').matches){const io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();let t0=performance.now();const a=t=>{if(drag)return;const p=Math.min(1,(t-t0)/1800),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;set(8+e*(92-8)*(p<1?1:1));if(p<1)requestAnimationFrame(a);else setTimeout(()=>{if(!drag)set(55)},500)};requestAnimationFrame(a)}},{threshold:.5});io.observe(b)}})();</script>'''

