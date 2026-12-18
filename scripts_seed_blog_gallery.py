"""Seed SEO blog posts + gallery images. Run: manage.py shell -c "exec(open('scripts_seed_blog_gallery.py',encoding='utf8').read())" """
import os, shutil
from PIL import Image
from django.conf import settings
from apps.blog.models import Blog, Category, Tag
from apps.frontend.models import Gallery

IMG = os.environ["MP_IMG_DIR"]   # scratchpad/img with extracted brochure images
M = settings.MEDIA_ROOT
def put(src, dst):
    im = Image.open(os.path.normpath(os.path.join(IMG, src))).convert("RGB"); im.thumbnail((1600, 1600))
    os.makedirs(os.path.dirname(os.path.join(M, dst)), exist_ok=True); im.save(os.path.join(M, dst), quality=84); return dst

P = "/tours/packages/?destination="
def cta(text, dest): return f'<p><strong><a href="{P}{dest}">{text}</a></strong> &middot; <a href="https://wa.me/919669667615">Chat with our experts on WhatsApp</a></p>'
POSTS = [
 dict(title="Ujjain Mahakaleshwar Darshan Guide: Bhasma Aarti, Timings & Best Places to Visit", cat="Spiritual", img=("ex_ujjain_8n9d/p5_253.jpg","blog/ujjain-mahakaleshwar-guide.jpg"), tags=["Ujjain","Mahakaleshwar","Jyotirlinga"],
  short="Planning a Ujjain yatra? Read our complete guide to Mahakaleshwar darshan, Bhasma Aarti registration, Mahakal Lok, nearby temples, best time and a simple 2-day plan.",
  body="""<p>Ujjain, on the banks of the Shipra River, is one of the seven sacred cities of Hinduism and home to <strong>Mahakaleshwar Jyotirlinga</strong>, one of the twelve Jyotirlingas of Lord Shiva. This guide covers everything first-time visitors ask before booking a Ujjain tour.</p>
<h2>Mahakaleshwar Temple Darshan</h2><p>The temple is open from the early hours of the morning until late night, and queues are longest on Mondays, Shravan Mondays, Mahashivratri and weekends. Many pilgrims choose the paid Sheeghra (fast) Darshan option, which shortens waiting time considerably. Always confirm the current rules on the temple's official channels before you travel.</p>
<h3>Bhasma Aarti: how to attend</h3><p>The Bhasma Aarti is performed in the very early morning and needs <strong>advance online registration</strong> through the official temple portal. Slots are limited, so book as soon as your dates are fixed and carry a valid photo ID.</p>
<h2>Top Places to Visit in Ujjain</h2><ul><li><strong>Mahakal Lok Corridor</strong> - a beautifully lit walkway with large sculptures of Shiva stories.</li><li><strong>Kal Bhairav Temple</strong> - the guardian deity of the city.</li><li><strong>Harsiddhi Mata Temple</strong> - a Shakti Peeth known for its evening lamp pillars (Deepmalika).</li><li><strong>Ram Ghat</strong> - the Shipra evening aarti is a must-see.</li><li><strong>Mangalnath Temple, Sandipani Ashram, Bade Ganesh Ji and Gadkalika Temple.</strong></li></ul>
<h2>Best Time to Visit Ujjain</h2><p>October to March is the most comfortable season. Summers are hot, and the monsoon (July-September) brings greenery but also heavy crowds during Shravan.</p>
<h2>Sample 2-Day Ujjain Plan</h2><p><strong>Day 1:</strong> Mahakaleshwar darshan, Mahakal Lok, Harsiddhi Temple and Ram Ghat aarti. <strong>Day 2:</strong> Kal Bhairav, Sandipani Ashram, Mangalnath, Gadkalika and local shopping before departure.</p>
<h2>How to Reach</h2><p>Ujjain is well connected by rail and is about 55 km from Indore airport (roughly 1.5 to 2 hours by road). Most visitors combine Ujjain with Omkareshwar and Indore in a 2N/3D or 3N/4D circuit.</p>
"""+cta("View Ujjain tour packages","ujjain")+"<h2>FAQs</h2><p><strong>Is Bhasma Aarti booking mandatory?</strong> Yes, advance online registration is required.</p><p><strong>How many days are enough for Ujjain?</strong> Two days cover the main temples comfortably.</p>"),
 dict(title="Omkareshwar Jyotirlinga Travel Guide: How to Reach, Parikrama & Best Time", cat="Spiritual", img=("ex_ujjain_8n9d/p5_256.jpg","blog/omkareshwar-guide.jpg"), tags=["Omkareshwar","Narmada","Jyotirlinga"],
  short="Everything about Omkareshwar Jyotirlinga: how to reach from Indore and Ujjain, Mamleshwar temple, Narmada parikrama, boat ride, best time and nearby places.",
  body="""<p>Omkareshwar sits on an island shaped like the sacred symbol <strong>Om</strong> in the Narmada River, Khandwa district. It is one of the twelve Jyotirlingas and a favourite stop on every Madhya Pradesh spiritual circuit.</p>
<h2>What to See</h2><ul><li><strong>Omkareshwar Temple</strong> - the main Jyotirlinga shrine on Mandhata island.</li><li><strong>Mamleshwar (Amareshwar) Temple</strong> - on the southern bank, traditionally visited together.</li><li><strong>Parikrama path</strong> - a scenic walk around the island with river views.</li><li><strong>Suspension bridge and Narmada ghats</strong> - great for photography and the evening Narmada aarti.</li><li><strong>Gauri Somnath and Siddhanath Temples.</strong></li></ul>
<h2>How to Reach Omkareshwar</h2><p>The most common route is by road from <strong>Indore (about 80 km, around 2 hours)</strong>. From Ujjain it is roughly 140 km (about 3 hours). A private AC cab is the easiest option; Omkareshwar Road is the nearest railway station.</p>
<h2>Best Time to Visit</h2><p>October to March has pleasant weather. During the monsoon the Narmada is full and beautiful, but boat rides may be restricted.</p>
<h2>Plan Your Trip</h2><p>Combine Omkareshwar with Ujjain and Maheshwar in a 3N/4D tour, or add Mandu for a 5N/6D spiritual and heritage circuit.</p>"""+cta("Explore Omkareshwar packages","omkareshwar")+"<h2>FAQs</h2><p><strong>Can Omkareshwar be done as a day trip from Indore?</strong> Yes, but an overnight stay lets you enjoy the evening aarti and parikrama without rushing.</p>"),
 dict(title="Kanha vs Bandhavgarh: Which Tiger Reserve Should You Choose?", cat="Wildlife", img=("kanha/p1_368.jpg","blog/kanha-vs-bandhavgarh.jpg"), tags=["Kanha","Bandhavgarh","Tiger Safari"],
  short="Kanha or Bandhavgarh? Compare landscape, tiger sightings, safari zones, best season and ideal trip length to pick the right tiger reserve in Madhya Pradesh.",
  body="""<p>Madhya Pradesh is India's tiger state, and <strong>Kanha</strong> and <strong>Bandhavgarh</strong> are the two reserves most travellers shortlist. Here is a practical comparison.</p>
<h2>Kanha National Park</h2><p>Set in the Maikal Hills, Kanha is known for open grassy meadows, sal forests and the hard-ground barasingha. It is the landscape that inspired Kipling's <em>The Jungle Book</em>. The park is large, so sightings are spread across multiple zones and the experience feels like classic jungle.</p>
<h2>Bandhavgarh National Park</h2><p>Smaller and compact, Bandhavgarh is famous for one of India's highest tiger densities and its history of white tigers of Rewa. The ruins of Bandhavgarh Fort add a heritage layer to the safari.</p>
<h2>Quick Comparison</h2><ul><li><strong>Best for scenery:</strong> Kanha.</li><li><strong>Best chance of a tiger sighting:</strong> Bandhavgarh is often preferred for density.</li><li><strong>Ideal stay:</strong> 2 nights each if you can combine both.</li><li><strong>Distance between the two:</strong> about 250 km (5-6 hours).</li></ul>
<h2>Best Time to Go</h2><p>Both parks open from October to June; tiger sightings peak between March and June. Core zones are closed during the monsoon (July-September) and on certain weekdays, so always check the current schedule.</p>
<h2>Our Recommendation</h2><p>If time permits, do both: a 4N/5D Jabalpur circuit with two nights in Kanha, two in Bandhavgarh and four jeep safaris gives you the best of each.</p>"""+cta("See wildlife safari packages","kanha-national-park")+"<p>Safari permits are limited and sell out early - book at least 60 days ahead for peak months.</p>"),
 dict(title="Pachmarhi Travel Guide: Best Places, Best Time & 3-Day Itinerary", cat="Travel Guide", img=("pachmarhi/p1_22.jpg","blog/pachmarhi-guide.jpg"), tags=["Pachmarhi","Hill Station","Satpura"],
  short="Plan the perfect Pachmarhi trip: top sightseeing spots, forest and non-forest Gypsy circuits, best time to visit and a practical 2-night, 3-day itinerary.",
  body="""<p>Pachmarhi, the only hill station of Madhya Pradesh, is nicknamed the <strong>Queen of Satpura</strong>. Cool air, waterfalls, caves and sunset points make it a perfect long weekend getaway.</p>
<h2>Non-Forest Circuit (Day 1)</h2><ul><li>Priyadarshini Point and Handi Khoh</li><li>Champak Jheel boating point</li><li>Jatashankar Cave - a natural cave shrine with a stream</li><li>Rajendra Giri sunset point and Green Valley</li><li>Bada Mahadev and Gupt Mahadev</li></ul>
<h2>Forest Circuit (Day 2)</h2><ul><li>Bee Fall - the most photographed waterfall</li><li>Pandav Caves, Reechgarh and Eco Point</li><li>Dhoopgarh - the highest point of Madhya Pradesh, famous for sunsets</li></ul><p>The forest circuit is done by authorised Gypsy only.</p>
<h2>Best Time to Visit</h2><p>October to June. Monsoon (July-September) is lush but slippery; winters are cool and ideal for sightseeing.</p>
<h2>How to Reach</h2><p>The nearest railway station is Pipariya (about 50 km), and Bhopal is roughly 200 km away. Many travellers combine Pachmarhi with Madhai (Satpura National Park) for a jungle safari.</p>
<h2>Where to Stay</h2><p>Choose between forest-view resorts and private villas such as our Pandav Green 3 BHK villa, ideal for families and groups of six.</p>"""+cta("Browse Pachmarhi packages","pachmarhi")),
 dict(title="Mandu Travel Guide: Jahaz Mahal, Rani Roopmati Pavilion & More", cat="Heritage", img=("mandu.jpg","blog/mandu-guide.jpg"), tags=["Mandu","Heritage","Afghan Architecture"],
  short="Discover Mandu, the 'City of Joy': Jahaz Mahal, Hindola Mahal, Baz Bahadur Palace, Rani Roopmati Pavilion, best time to visit and how to include it in your tour.",
  body="""<p>Perched on the Vindhya plateau, <strong>Mandu</strong> is a fortress city of palaces, mosques and tombs celebrated for its Afghan architecture and the love story of Baz Bahadur and Rani Roopmati.</p>
<h2>Must-See Monuments</h2><ul><li><strong>Jahaz Mahal</strong> - the Ship Palace between two lakes.</li><li><strong>Hindola Mahal</strong> - the swinging palace with slanting walls.</li><li><strong>Hoshang Shah's Tomb and Jami Masjid</strong> - early Indian marble and Afghan design.</li><li><strong>Baz Bahadur Palace and Rani Roopmati Pavilion</strong> - with sweeping views over the Narmada valley.</li><li><strong>Rewa Kund, Champa Baoli, Ashrafi Mahal and Nilkanth Palace.</strong></li></ul>
<h2>Best Time to Visit</h2><p>Monsoon turns Mandu emerald green and is spectacular; winter (October-February) is best for comfortable all-day sightseeing.</p>
<h2>How to Reach</h2><p>Mandu is about 95 km from Indore (around 2.5 hours). It fits naturally into a Ujjain-Omkareshwar-Maheshwar-Mandu-Indore 5N/6D circuit.</p>"""+cta("View Mandu tour packages","mandu")),
 dict(title="Best Time to Visit Madhya Pradesh: Month-by-Month Travel Guide", cat="Travel Guide", img=("gwalior/p1_18.jpg","blog/best-time-madhya-pradesh.jpg"), tags=["Madhya Pradesh","Travel Tips","Seasons"],
  short="When should you visit Madhya Pradesh? A month-by-month guide covering tiger safaris, heritage tours, spiritual yatras and hill-station getaways.",
  body="""<p>Madhya Pradesh is a year-round destination, but the best month depends on what you want to do.</p>
<h2>October to February - Best for Almost Everything</h2><p>Pleasant weather makes this the peak season for heritage tours (Khajuraho, Orchha, Gwalior, Sanchi), spiritual circuits (Ujjain, Omkareshwar) and hill stations like Pachmarhi.</p>
<h2>March to June - Tiger Season</h2><p>Heat is high, but water holes draw tigers into the open, so <strong>sightings peak in Kanha, Bandhavgarh, Pench, Satpura and Panna</strong>. Go for early-morning safaris.</p>
<h2>July to September - Monsoon</h2><p>Tiger reserves' core zones are closed, but the countryside is spectacular. Great for Mandu, Bhedaghat's Marble Rocks and Dhuandhar Falls, and for Shravan darshan in Ujjain.</p>
<h2>Quick Planner</h2><ul><li><strong>Tiger safari:</strong> March-June (parks open October-June).</li><li><strong>Heritage:</strong> October-March.</li><li><strong>Spiritual yatra:</strong> October-March, or Shravan for festive crowds.</li><li><strong>Hill station:</strong> October-June.</li></ul><p>Not sure when to go? Tell us your interests and dates and we will suggest the ideal itinerary.</p>"""+cta("Browse all Madhya Pradesh packages","")),
 dict(title="Sanchi, Bhimbetka & Bhopal: A 3-Day Heritage Itinerary", cat="Heritage", img=("bhopal/p1_48.jpg","blog/sanchi-bhimbetka-bhopal.jpg"), tags=["Sanchi","Bhimbetka","Bhopal"],
  short="Two UNESCO World Heritage Sites and the City of Lakes in three days: a practical Bhopal-Sanchi-Bhimbetka itinerary with travel times and tips.",
  body="""<p>Bhopal is the perfect base for two <strong>UNESCO World Heritage Sites</strong>: the Buddhist monuments of Sanchi and the prehistoric Bhimbetka Rock Shelters.</p>
<h2>Day 1: Bhopal City of Lakes</h2><p>Upper Lake (Bhojtal), Van Vihar, Tribal Museum, Bharat Bhavan, Taj-ul-Masjid and Birla Temple.</p>
<h2>Day 2: Sanchi and Udayagiri</h2><p>About 50 km from Bhopal (1-1.5 hours). See the Great Stupa with its carved gateways built in the era of Emperor Ashoka, the Ashoka Pillar, monasteries and the Sanchi Museum, then the Gupta-period Udayagiri Caves.</p>
<h2>Day 3: Bhojpur and Bhimbetka</h2><p>Visit the giant Shiva lingam at Bhojeshwar Temple and then Bhimbetka, where rock paintings span tens of thousands of years.</p>
<h2>Tips</h2><ul><li>Carry water and sun protection for Sanchi and Bhimbetka.</li><li>Monument tickets are extra; early mornings are the best for photography.</li></ul>"""+cta("View Bhopal packages","bhopal")),
 dict(title="Why Travel Agents Choose a DMC for Madhya Pradesh Tours (B2B Guide)", cat="B2B Guide", img=("ex_ujjain_8n9d/p7_289.jpg","blog/dmc-madhya-pradesh-b2b.jpg"), tags=["DMC","B2B","Travel Agents"],
  short="How a destination management company in Madhya Pradesh helps travel agents with net B2B rates, white-label itineraries, reliable ground handling and 24x7 support.",
  body="""<p>For travel agents and tour operators, selling Madhya Pradesh means coordinating hotels, drivers, permits and guides across long distances. A local <strong>destination management company (DMC)</strong> removes that complexity.</p>
<h2>Key Benefits of Working with a DMC</h2><ul><li><strong>Net B2B rates</strong> on hotels, vehicles and packages, so you control your margin.</li><li><strong>White-label itineraries</strong> in PDF and editable Word format to send under your own brand.</li><li><strong>Single point of contact</strong> for confirmations, vouchers and on-trip support.</li><li><strong>Local expertise</strong> in safari permits, temple darshan arrangements and seasonal closures.</li></ul>
<h2>What MP Visit Offers Partners</h2><p>MP Visit covers Indore, Ujjain, Omkareshwar, Maheshwar, Mandu, Bhopal, Sanchi, Pachmarhi, Kanha, Bandhavgarh, Gwalior, Orchha, Khajuraho and Panna, with ready packages and fully customised itineraries.</p>
<p><a href="/pages/become-a-partner/">Become a partner</a> or <a href="/pages/white-label-itinerary/">browse white-label itineraries</a>.</p>"""+cta("See ready-to-sell packages","")),
]
for d in POSTS:
    cat,_ = Category.objects.get_or_create(name=d["cat"])
    src,dst = d["img"]; put(src,dst)
    b,_ = Blog.objects.get_or_create(title=d["title"], defaults=dict(short_description=d["short"], content=d["body"], category=cat))
    b.short_description=d["short"]; b.content=d["body"]; b.category=cat; b.image=dst; b.is_published=True; b.save()
    b.tags.set([Tag.objects.get_or_create(name=t)[0] for t in d["tags"]])
print("blogs",Blog.objects.count())

GAL=[("Gwalior Fort at Sunset","gwalior/p1_18.jpg"),("Man Mandir Palace, Gwalior","gwalior/p1_32.jpg"),("Jai Vilas Palace, Gwalior","gwalior/p3_60.jpg"),("Royal Cenotaphs of Orchha","gwalior/p4_66.jpg"),("Raneh Falls, Panna","gwalior/p6_78.jpg"),
 ("Taj-ul-Masjid, Bhopal","bhopal/p2_66.jpg"),("Boats on the Upper Lake, Bhopal","bhopal/p2_77.jpg"),("Bhimbetka Rock Paintings","bhopal/p1_48.jpg"),("Bhojeshwar Temple, Bhojpur","bhopal/p1_52.jpg"),("Pachmarhi Valley","pachmarhi/p1_41.jpg"),
 ("Pachmarhi - Queen of Satpura","pachmarhi/p1_22.jpg"),("Waterfall in Pachmarhi","pachmarhi/p1_45.jpg"),("Dhoopgarh Sunset View","pachmarhi/p1_50.jpg"),("Jatashankar Cave Walkway","pachmarhi/p2_63.jpg"),("Bee Fall, Pachmarhi","pachmarhi/p3_76.jpg"),
 ("Sanchi Great Stupa","ex_ujjain_8n9d/p1_27.jpg"),("Tiger at a Water Hole","ex_ujjain_8n9d/p2_217.jpg"),("Indore Street Food and Sarafa","ex_ujjain_8n9d/p3_224.jpg"),("Tiger Safari Trail","ex_ujjain_8n9d/p5_250.jpg"),("Shiva Statue, Ujjain","ex_ujjain_8n9d/p5_253.jpg"),
 ("Kanha Tiger Reserve","kanha/p1_368.jpg"),("Mandu Jahaz Mahal Complex","mandu.jpg")]
for i,(t,s) in enumerate(GAL):
    dst=f"gallery/mpvisit-{i+1:02d}.jpg"; put(s,dst)
    g,_=Gallery.objects.get_or_create(title=t, defaults=dict(image=dst)); g.image=dst; g.is_active=True; g.save()
print("gallery",Gallery.objects.count())
