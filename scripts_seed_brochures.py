"""Seed packages / white-label itineraries / destination images from the MPVisit brochure folder.
Run: python manage.py shell < scripts_seed_brochures.py   (idempotent; keyed by slug / title)."""
from decimal import Decimal
from django.utils.text import slugify
from apps.tours.models import Activity, Destination, TourItinerary, TourPackage
from apps.frontend.models import WhiteLabelItinerary

WA = "919669667615"
TERMS = ("<ul><li>50% advance at the time of booking confirmation; balance 50% before 15 days of tour start.</li>"
 "<li>Check-in / check-out as per hotel policy.</li><li>All rates are per person and valid for resident Indian citizens only.</li>"
 "<li>Rooms are held for 24 hours only.</li><li>Any amendment in booking: Rs. 500 per person communication charge.</li>"
 "<li>Hotel category: 3 star. Innova upgrade: Rs. 1,500 per day per vehicle extra.</li></ul>")
CANCEL = ("<ul><li>20 days or more prior to departure: no charges.</li><li>20 to 15 days prior: 25% of tour cost.</li>"
 "<li>15 to 6 days prior: 50% of tour cost.</li><li>Within 6 days / no show: 100%.</li></ul>"
 "<p>We will try to refund the maximum amount recovered from hotels and transport.</p>")
EXC = ("<ul><li>Airfare / train tickets</li><li>Monument entry tickets, camera fees and guide charges</li>"
 "<li>Jeep / boat safari permits (where applicable)</li><li>Personal expenses</li><li>Early check-in / late check-out</li>"
 "<li>Anything not mentioned in inclusions</li></ul>")

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def day(*pts, note=""):
    return ul(pts) + (f"<p><em>{note}</em></p>" if note else "")

PKGS = [
 dict(slug="ex-gwalior-6n7d-heritage-wildlife-tour", title="Ex Gwalior | 6N / 7D Heritage & Wildlife Tour", days=7, nights=6,
  cover="tours/packages/ex-gwalior-6n7d.jpg", pdf="tours/itineraries/ex-gwalior-6n7d.pdf",
  dests=["Gwalior","Orchha","Khajuraho","Panna National Park"], acts=["Fort Exploration","Heritage Walks","Light & Sound Shows","Jeep Safari","Waterfall Visits","Temple Darshan"],
  price=None, overview="<p>A seven-day circuit through Madhya Pradesh's heritage heartland: Gwalior Fort and Jai Vilas Palace, the royal cenotaphs of Orchha, the UNESCO-listed temples of Khajuraho and a jeep safari in Panna Tiger Reserve.</p>",
  highlights=["2 nights Gwalior - Gwalior Fort, Man Mandir, Jai Vilas Palace","Orchha Fort complex and Ram Raja Temple aarti","UNESCO Khajuraho temples (Western, Eastern and Southern groups)","Raneh Falls and Ken Gharial Sanctuary","Jeep safari in Panna National Park","Optional Sound & Light shows at Orchha and Khajuraho"],
  inc=["06 nights accommodation (Gwalior, Orchha, Khajuraho, Panna)","Meals as per plan","Private vehicle for sightseeing and transfers","All applicable hotel taxes","Pick-up and drop from Gwalior Airport / Railway Station","Toll tax, parking and driver allowance"],
  it=[("Arrival at Gwalior", day("Meet and greet at Gwalior Railway Station / Airport and transfer to hotel","Afternoon sightseeing: Gwalior Fort ('Gibraltar of India'), Man Mandir Palace, Sas Bahu Temple, Teli Ka Mandir","Evening: local markets and Gwalior's famous sweets","Overnight: Gwalior")),
      ("Gwalior - Orchha (125 km, 2.5-3 hrs)", day("Visit Jai Vilas Palace, Gujari Mahal Museum, Tansen Tomb and Sun Temple","Proceed to Orchha and check in","Evening walk along the Betwa River, aarti at Ram Raja Temple, optional Sound & Light show at Orchha Fort","Overnight: Orchha")),
      ("Orchha - Khajuraho (175 km, 4 hrs)", day("Explore Orchha Fort complex, Jahangir Mahal, Raja Mahal, Chaturbhuj Temple and the Royal Cenotaphs","Drive to Khajuraho and check in","Optional Sound & Light show","Overnight: Khajuraho")),
      ("Khajuraho Sightseeing", day("UNESCO temples - Western group: Kandariya Mahadeva, Lakshmana, Vishwanath, Devi Jagdambi, Chitragupta","Eastern group: Jain temples, Parsvanath, Adinath; Southern group: Duladeo, Chaturbhuj","Shopping for handicrafts and stone carvings","Overnight: Khajuraho")),
      ("Khajuraho - Raneh Falls - Panna", day("Visit Raneh Falls (a 'mini Grand Canyon') and Ken Gharial Sanctuary","Proceed to Panna National Park and check in at the wildlife resort","Overnight: Panna")),
      ("Panna National Park Safari", day("Early-morning jeep safari - tiger, leopard, sloth bear, wolf, hyena, crocodiles and 250+ bird species","Afternoon: Pandav Falls and Pandav Caves","Overnight: Panna")),
      ("Panna - Khajuraho / Departure", day("After breakfast drive back to Khajuraho (90 km, 2 hrs)","Transfer to Khajuraho Airport, Satna or Jhansi Railway Station","Tour ends with happy memories"))]),
 dict(slug="ex-bhopal-6n7d-sanchi-bhimbetka-pachmarhi-tour", title="Ex Bhopal | 6N / 7D Sanchi, Bhimbetka, Madhai & Pachmarhi Tour", days=7, nights=6,
  cover="tours/packages/ex-bhopal-6n7d.jpg", pdf="tours/itineraries/ex-bhopal-6n7d.pdf",
  dests=["Bhopal","Sanchi","Bhimbetka","Bhojpur","Madhai","Pachmarhi"], acts=["Heritage Walks","Archaeological Tours","Jungle Safari","Hill Station Sightseeing","Waterfall Visits","Sunset Point Visits"],
  price=None, overview="<p>Heritage, nature, wildlife and spirituality in one seven-day tour: the City of Lakes, UNESCO sites Sanchi and Bhimbetka, Satpura National Park at Madhai and two full days in the hill station of Pachmarhi.</p>",
  highlights=["UNESCO Sites - Sanchi Stupa and Bhimbetka Rock Shelters","Bhojeshwar Mahadev Temple, Bhojpur","Satpura National Park, Madhai - jeep / boat safari (optional)","Two full-day Gypsy tours in Pachmarhi","Dhoopgarh sunset, Bee Falls, Jatashankar, Bada Mahadev and Gupt Mahadev"],
  inc=["06 nights accommodation (Bhopal, Madhai, Pachmarhi)","Meals as per plan","Private vehicle for sightseeing and transfers","All applicable hotel taxes","Pick-up and drop from Bhopal Airport / Railway Station","Toll tax, parking and driver allowance"],
  it=[("Arrival at Bhopal", day("Meet and greet and transfer to hotel","Explore the City of Lakes: Upper Lake (Bhojtal), Van Vihar National Park, Tribal Museum, Bharat Bhavan, Taj-ul-Masjid, Birla Temple","Optional boat ride at Upper Lake","Overnight: Bhopal")),
      ("Bhopal - Sanchi - Udayagiri - Bhopal (50 km, 1-1.5 hrs)", day("Great Stupa (UNESCO), Ashoka Pillar, Buddhist monasteries, Sanchi Museum","Udayagiri Caves (Gupta period rock-cut caves)","Return to Bhopal. Overnight: Bhopal")),
      ("Bhopal - Bhojpur - Bhimbetka - Madhai (180 km, 5-6 hrs)", day("Bhojeshwar Mahadev Temple - giant Shiva lingam, unfinished temple of Raja Bhoj","Bhimbetka Rock Shelters (UNESCO) - prehistoric cave paintings","Check in at the resort in Madhai and enjoy sunset on the Denwa River","Overnight: Madhai")),
      ("Madhai - Pachmarhi (130 km, 3.5 hrs)", day("Early morning optional jeep or boat safari in Satpura National Park (subject to permit)","Drive to Pachmarhi and check in","Evening: Pandav Caves, Catholic Church, Pachmarhi Market","Overnight: Pachmarhi")),
      ("Pachmarhi Local Sightseeing (Gypsy Tour)", day("Non-forest circuit: Priyadarshini Point, Champak Jheel Boating Point, Jatashankar Cave, Rajendra Giri Sunset Point, Handi Khoh, Bada Mahadev and Gupt Mahadev, Green Valley","Dinner and overnight stay in Pachmarhi")),
      ("Pachmarhi Forest Sightseeing (Gypsy Tour)", day("Full-day forest tour by authorised Gypsy: Bee Fall, Pandav Cave, Museum, Reechgarh, Bhavya Darshan, Eco Point, Dhoopgarh sunset view","Dinner and overnight stay in Pachmarhi")),
      ("Pachmarhi - Pipariya / Bhopal Departure (210 km, 5 hrs)", day("After breakfast check out and drive back to Pipariya / Bhopal","Drop at airport / railway station"))]),
 dict(slug="ex-pipariya-pachmarhi-2n3d-getaway", title="Ex Pipariya | Pachmarhi 2N / 3D Getaway", days=3, nights=2,
  cover="tours/packages/ex-pipariya-pachmarhi-2n3d.jpg", pdf="tours/itineraries/ex-pipariya-pachmarhi-2n3d.pdf",
  dests=["Pachmarhi"], acts=["Hill Station Sightseeing","Waterfall Visits","Sunset Point Visits","Nature Walks"],
  price=None, overview="<p>The 'Queen of Satpura' in three days - non-forest and forest sightseeing by Gypsy covering caves, waterfalls and sunset points.</p>",
  highlights=["Jatashankar Cave, Bada Mahadev and Gupt Mahadev","Priyadarshini Point and Champak Jheel boating point","Bee Fall, Pandav Caves and Reechgarh","Dhoopgarh sunset view - highest point of Madhya Pradesh"],
  inc=["2 nights stay in Pachmarhi","Meals as per plan","Forest and non-forest sightseeing by Gypsy","Pick-up and drop from Pipariya"],
  it=[("Arrival in Pachmarhi - Non-Forest Sightseeing", day("Early-morning pick-up from Pipariya, check in and relax","Gypsy tour: Priyadarshini Point, Champak Jheel Boating Point, Jatashankar Cave, Rajendra Giri Sunset Point, Handi Khoh, Bada Mahadev and Gupt Mahadev, Green Valley","Dinner and overnight stay in Pachmarhi")),
      ("Forest Sightseeing Tour", day("Full-day forest tour by authorised Gypsy: Bee Fall, Pandav Caves, Museum, Reechgarh, Bhavya Darshan, Eco Point, Dhoopgarh sunset view","Dinner and overnight stay in Pachmarhi")),
      ("Departure", day("Breakfast and check-out","Drop at Pipariya Railway Station"))]),
 dict(slug="pachmarhi-madhai-satpura-2n3d-tour", title="Pachmarhi & Madhai (Satpura) 2N / 3D Tour", days=3, nights=2,
  cover="tours/packages/pachmarhi-madhai-2n3d.jpg", pdf=None,
  dests=["Pachmarhi","Madhai","Satpura National Park"], acts=["Hill Station Sightseeing","Jungle Safari","Bird Watching","River Boating"],
  price=None, overview="<p>Hill-station sightseeing in Pachmarhi followed by a jungle safari at Madhai on the edge of Satpura National Park. Pick-up and drop from Pipariya, Bhopal or Jabalpur.</p>",
  highlights=["Non-forest and forest Gypsy sightseeing in Pachmarhi","Jungle safari at Madhai (advance permit booking)","Optional Denwa river boat ride, nature walk and bird watching","Pick-up / drop from Pipariya, Bhopal or Jabalpur"],
  inc=["2 nights hotel / resort stay","Meals as mentioned (Lunch and dinner Day 1, breakfast and dinner Day 2, all meals Day 3)","Gypsy sightseeing in Pachmarhi","Transfers by private vehicle"],
  it=[("Pipariya - Pachmarhi", day("Meet at Pipariya Railway Station and drive to Pachmarhi, the 'Queen of Satpura'","Check in, lunch at the resort","Non-forest Gypsy sightseeing: Priyadarshini Point, Champak Jheel, Jatashankar Cave, Rajendra Giri Sunset Point, Handi Khoh, Bada Mahadev, Gupt Mahadev, Green Valley","Dinner and overnight stay"),),
      ("Pachmarhi Sightseeing - Madhai", day("Full-day forest Gypsy tour: Bee Fall, Pandav Cave, Museum, Reechgarh, Bhavya Darshan, Eco Point, Dhoopgarh sunset view","Transfer to Madhai, check in and relax","Meals: breakfast and dinner")),
      ("Madhai Jungle Safari - Departure", day("5:30 am jungle safari (as per advance permit booking)","Breakfast and rest; optional boat ride on the Denwa River, nature walk, bird watching (extra cost)","Optional afternoon safari (2:00 pm reporting)","Evening drive to Pipariya with dinner at a restaurant, drop at Pipariya / Bhopal / Jabalpur"))]),
 dict(slug="ex-jabalpur-kanha-bandhavgarh-4n5d-wildlife-tour", title="Ex Jabalpur | Kanha & Bandhavgarh 4N / 5D Wildlife Tour", days=5, nights=4,
  cover="tours/packages/ex-jabalpur-kanha-bandhavgarh-4n5d.jpg", pdf="tours/itineraries/ex-jabalpur-kanha-bandhavgarh-4n5d.pdf",
  dests=["Jabalpur","Kanha National Park","Bandhavgarh National Park"], acts=["Jeep Safari","Jungle Safari","Wildlife Photography","Tiger Tracking","Bird Watching"],
  price=None, overview="<p>The wild heart of Madhya Pradesh - two nights at Kanha and two at Bandhavgarh with four jeep safaris, all meals and private AC transfers from Jabalpur.</p>",
  highlights=["2 nights Kanha + 2 nights Bandhavgarh in jungle resorts","4 jeep safaris (2 morning + 2 afternoon)","All meals included","Tiger, leopard, barasingha, gaur, wild dog, peacock","Best time: October to June (peak tiger sightings March-June)"],
  inc=["2 nights accommodation in Kanha","2 nights accommodation in Bandhavgarh","All meals","2 morning and 2 afternoon jeep safaris (subject to permit availability)","All transfers by private AC vehicle","Driver allowance, toll tax and parking"],
  it=[("Arrival at Kanha National Park", day("Arrive at Jabalpur / Nagpur / Raipur Airport or Railway Station and transfer to Kanha","Check in at the jungle resort, lunch, nature walk","Optional wildlife presentation or village visit","Dinner and overnight stay at Kanha")),
      ("Kanha National Park Safari", day("Early morning tea and morning jeep safari","Breakfast, relax, lunch","Afternoon jeep safari - tiger, leopard, barasingha, wild dog, gaur and birds","Dinner and overnight stay at Kanha")),
      ("Kanha - Bandhavgarh (250 km, 5-6 hrs)", day("Early breakfast and check-out; scenic drive to Bandhavgarh","Check in, lunch, optional village walk or bird watching","Dinner and overnight stay at Bandhavgarh")),
      ("Bandhavgarh National Park Safari", day("Morning jeep safari, breakfast, lunch","Afternoon jeep safari in one of India's highest tiger-density reserves","Dinner and overnight stay at Bandhavgarh")),
      ("Departure", day("Breakfast and check-out","Transfer to Jabalpur Airport / Railway Station (170 km, 4-5 hrs)"))],
  extra_terms="<p>Both parks are closed on certain days and through the monsoon (Jul-Sep). Carry neutral-coloured clothing, a hat and binoculars.</p>"),
 dict(slug="ex-ujjain-8n9d-madhya-pradesh-grand-tour", title="Ex Ujjain | 8N / 9D Madhya Pradesh Grand Tour", days=9, nights=8,
  cover="tours/packages/ex-ujjain-8n9d.jpg", pdf="tours/itineraries/ex-ujjain-8n9d.pdf",
  dests=["Ujjain","Indore","Pachmarhi","Kanha National Park","Jabalpur","Bhedaghat","Bhimbetka","Sanchi","Bhopal"], acts=["Temple Darshan","Street Food Tasting","Hill Station Sightseeing","Jeep Safari","Archaeological Tours","Heritage Walks"],
  price=None, overview="<p>Nine days across Madhya Pradesh: Mahakal in Ujjain, Indore's royal landmarks and Sarafa street food, Pachmarhi's caves and sunsets, tiger safaris in Kanha, Marble Rocks at Bhedaghat and UNESCO sites at Bhimbetka and Sanchi.</p>",
  highlights=["Mahakaleshwar Jyotirlinga and Kshipra aarti","Rajwada, Lal Bagh Palace and Sarafa Bazaar food trail","Pandav Caves, Jata Shankar and Dhoopgarh sunset in Pachmarhi","Jeep safari in Kanha Tiger Reserve","Dhuandhar Falls and Marble Rocks boat ride","Bhimbetka rock art and Sanchi Stupa (UNESCO)"],
  inc=["8 nights hotel accommodation (3 star)","Private AC vehicle for the entire tour","Sightseeing as per itinerary","Driver allowance, toll and parking"],
  extra_inc_note="<p><strong>Per-person rates (brochure):</strong> Sedan Rs. 35,000 | Ertiga Rs. 26,950 | Crysta Rs. 30,470 - confirm on WhatsApp for your group size.</p>",
  it=[("Arrival at Ujjain - City of Mahakal", day("Visit Mahakaleshwar Temple, Kal Bhairav Temple, Ram Ghat and Sandipani Ashram","Evening aarti on the banks of the Kshipra River","Overnight: Ujjain")),
      ("Ujjain - Indore", day("Rajwada Palace, Lal Bagh Palace, Khajrana Ganesh Temple","Evening Sarafa Bazaar food trail","Overnight: Indore")),
      ("Indore - Pachmarhi", day("Drive to Pachmarhi, the only hill station of Madhya Pradesh","Evening at leisure or local market walk","Overnight: Pachmarhi")),
      ("Discover Pachmarhi", day("Jata Shankar Cave and Gupt Mahadev, Pandav Caves","Dhoopgarh sunset, Bee Falls, Bada Mahadev, Reechgarh","Overnight: Pachmarhi")),
      ("Pachmarhi - Kanha", day("Drive to Kanha National Park and settle into the forest resort","Evening free to relax","Overnight: Kanha")),
      ("Kanha National Park Safari", day("Early morning jeep safari for Royal Bengal Tigers and Barasingha","Kanha Museum; optional second safari in the evening","Overnight: Kanha")),
      ("Kanha - Jabalpur", day("Dhuandhar Waterfall and boat ride through Marble Rocks at Bhedaghat","Chausath Yogini Temple","Overnight: Jabalpur")),
      ("Jabalpur - Bhimbetka - Sanchi", day("Bhimbetka Rock Shelters - 30,000-year-old cave paintings","Sanchi: Great Stupa, Ashoka Pillar and monasteries","Overnight: Sanchi")),
      ("Sanchi - Bhopal Departure", day("Drive to Bhopal; optional Upper Lake, Tribal Museum or Bharat Bhavan","Drop at Bhopal Railway Station / Airport"))]),
 dict(slug="ujjain-omkareshwar-maheshwar-mandu-indore-5n6d-circuit", title="Ujjain, Omkareshwar, Maheshwar, Mandu & Indore 5N / 6D Spiritual & Heritage Circuit", days=6, nights=5,
  cover="tours/packages/ex-indore-5n6d-mandu.jpg", offer="tours/offers/flyer-ujjain-mandu-5n6d.jpg", pdf=None,
  dests=["Ujjain","Omkareshwar","Maheshwar","Mandu","Indore"], acts=["Jyotirlinga Yatra","Temple Darshan","Heritage Walks","Fort Exploration","Narmada Parikrama","Local Food Walks"],
  price=16500, offer_text="Rs. 16,500 pp with Ertiga (group of 12) | Rs. 17,800 pp with Innova Crysta | Child below 5 yrs complimentary",
  overview="<p>A six-day spiritual and heritage circuit: two Jyotirlingas, the Holkar capital Maheshwar, the Afghan architecture of Mandu and Indore's food and palaces. Breakfast and dinner included.</p><p>Rate is per person for a group of 12 (Ertiga: Rs. 16,500, Innova Crysta: Rs. 17,800). Child below 5 years complimentary.</p>",
  highlights=["Mahakaleshwar Jyotirlinga and Mahakal Lok Corridor","Omkareshwar Jyotirlinga, Mamleshwar and Narmada parikrama","Ahilya Fort and Maheshwari saree weaving centre","Full-day Mandu - Jahaz Mahal, Hindola Mahal, Baz Bahadur Palace, Rani Roopmati Pavilion","Indore - Rajwada, Lal Bagh and Chappan Dukan"],
  inc=["05 nights stay in 3-star hotels with breakfast and dinner","AC vehicle for the entire tour","Pick-up and drop (Ujjain or Indore)","Driver allowance, toll tax and parking","All sightseeing as per itinerary"],
  it=[("Arrival Ujjain - Local Sightseeing", day("Mahakaleshwar Jyotirlinga, Mahakal Lok Corridor, Bade Ganesh, Harsiddhi Mata, Kal Bhairav, Sandipani Ashram, Ram Ghat and evening aarti","Dinner and overnight: Ujjain")),
      ("Ujjain - Omkareshwar", day("Omkareshwar Jyotirlinga, Mamleshwar Temple, parikrama, suspension bridge, optional Narmada boat ride, Gauri Somnath and Siddhanath temples","Dinner and overnight: Omkareshwar")),
      ("Omkareshwar - Maheshwar", day("Ahilya Fort, Ahilyeshwar Temple, Narmada Ghat, Rajwada, Ek Mukhi Datta Temple, Maheshwari saree weaving centre","Dinner and overnight: Maheshwar")),
      ("Full Day Mandu Sightseeing", day("Jahaz Mahal, Hindola Mahal, Jami Masjid, Hoshang Shah's Tomb, Baz Bahadur Palace, Rani Roopmati Pavilion, Rewa Kund, Champa Baoli, Ashrafi Mahal, Nilkanth Palace","Dinner and overnight: Mandu")),
      ("Mandu - Indore", day("Rajwada Palace, Lal Bagh Palace, Kanch Mandir, Annapurna Temple, Khajrana Ganesh Temple, Chappan Dukan","Dinner and overnight: Indore")),
      ("Indore Departure", day("Breakfast, check-out and drop at Indore Airport / Railway Station"))]),
 dict(slug="indore-omkareshwar-ujjain-4n5d-jyotirlinga-tour", title="Indore, Omkareshwar & Ujjain 4N / 5D Jyotirlinga Tour", days=5, nights=4,
  cover="tours/packages/EX-Indore_2N_3D.png", pdf=None,
  dests=["Indore","Omkareshwar","Ujjain"], acts=["Jyotirlinga Yatra","Temple Darshan","Ghat Aarti","Street Food Tasting"],
  price=11950, offer_text="Rs. 11,950 per person (triple sharing, group of 3, Ertiga)",
  overview="<p>Five days covering Indore, Omkareshwar and two nights in Ujjain with the option of the famous Bhasma Aarti. 3-star stay, daily breakfast, private AC Ertiga.</p><p>Rate Rs. 11,950 per person is based on 3 guests in one triple room.</p>",
  highlights=["Indore palaces and Chappan Dukan","Omkareshwar Jyotirlinga and Narmada aarti","Two nights in Ujjain - Mahakal Corridor, optional Bhasma Aarti","Kal Bhairav, Mangalnath, Sandipani Ashram, ISKCON, Chintaman Ganesh, Gadkalika"],
  inc=["4 nights accommodation (1 Indore, 1 Omkareshwar, 2 Ujjain)","Daily breakfast","Private AC Ertiga for the entire tour","Pick-up and drop from Indore Airport / Railway Station","Sightseeing as per itinerary","Driver allowance, fuel, toll and parking"],
  exc_extra=["Temple VIP darshan charges","Bhasma Aarti registration","Boat ride charges","Lunch and dinner (unless specified)","GST (if applicable)"],
  it=[("Arrival in Indore", day("Transfer to hotel and local sightseeing: Rajwada Palace, Lal Bagh Palace, Kanch Mandir, Khajrana Ganesh Temple, Annapurna Temple, Chappan Dukan","Overnight: Indore")),
      ("Indore - Omkareshwar (80 km, 2 hrs)", day("Omkareshwar Jyotirlinga, Mamleshwar Temple, parikrama, suspension bridge, optional boat ride, sunset and Narmada aarti","Overnight: Omkareshwar")),
      ("Omkareshwar - Ujjain (140 km, 3 hrs)", day("Mahakaleshwar Jyotirlinga, Mahakal Corridor, Bade Ganesh Ji, Harsiddhi Temple and evening Mahakal Sandhya Aarti","Overnight: Ujjain")),
      ("Full Day Ujjain Sightseeing", day("Optional Bhasma Aarti (advance online registration)","Kal Bhairav, Mangalnath, Sandipani Ashram, ISKCON, Chintaman Ganesh, Ram Ghat, Gadkalika","Overnight: Ujjain")),
      ("Departure", day("Breakfast, check-out and transfer to Indore Airport / Railway Station"))]),
]

EXTRA_DEST = {"Gwalior":"gwalior","Orchha":"orchha","Panna National Park":"panna","Bhopal":"bhopal","Sanchi":"sanchi","Bhimbetka":"bhimbetka","Bhojpur":"bhojpur","Mandu":"mandu","Madhai":"madhai","Bhedaghat":"bhedaghat"}
for n, f in EXTRA_DEST.items():
    d = Destination.objects.get(name=n)
    if not d.image: d.image = f"destinations/{f}.jpg"; d.save()

for p in PKGS:
    pk, _ = TourPackage.objects.get_or_create(slug=p["slug"], defaults=dict(title=p["title"], days=p["days"], nights=p["nights"], overview=p["overview"], cancellation_policy=CANCEL))
    pk.title=p["title"]; pk.days=p["days"]; pk.nights=p["nights"]; pk.overview=p["overview"]
    pk.cover_image=p["cover"]; pk.whatsapp_number=WA; pk.is_active=True
    if p.get("pdf"): pk.itinerary_file=p["pdf"]
    if p.get("offer"): pk.offer_image=p["offer"]
    pk.offer_text=p.get("offer_text","")
    if p["price"]: pk.price_type="fixed"; pk.price=Decimal(p["price"]); pk.show_price=True
    else: pk.price_type="on_request"; pk.price=None
    pk.highlights=ul(p["highlights"]); pk.included=ul(p["inc"])+p.get("extra_inc_note","")
    pk.excluded=EXC if not p.get("exc_extra") else ul(p["exc_extra"]+["Airfare / train tickets","Personal expenses","Camera fees and guide charges"])
    pk.terms_and_conditions=TERMS+p.get("extra_terms",""); pk.cancellation_policy=CANCEL
    pk.save()
    pk.destinations.set(Destination.objects.filter(name__in=p["dests"])); pk.activities.set(Activity.objects.filter(name__in=p["acts"]))
    pk.save()
    pk.itineraries.all().delete()
    for i,(t,d) in enumerate(p["it"],1): TourItinerary.objects.create(package=pk, day=i, title=t, description=d)
    print(pk.tour_id, pk.title, pk.itineraries.count())

# existing packages: attach offer flyers + brochure PDFs
for slug, offer, pdf in [("ex-indore-2n-3d-complete-tour","tours/offers/flyer-jyotirlinga-2n3d-vip.jpg","tours/itineraries/ex-indore-2n3d.pdf"),
                         ("ex-indore-3n-4d-complete-tour",None,"tours/itineraries/ex-indore-3n4d.pdf"),
                         ("kanha-bandhavgarh-wildlife-safari-special","tours/offers/flyer-kanha-bandhavgarh.jpg",None),
                         ("pachmarhi-3-bhk-villa-pandav-green","tours/offers/flyer-pachmarhi-pandav-green.jpg",None)]:
    pk = TourPackage.objects.get(slug=slug)
    if offer: pk.offer_image = offer
    if pdf: pk.itinerary_file = pdf
    if slug=="kanha-bandhavgarh-wildlife-safari-special": pk.cover_image="tours/packages/kanha-bandhavgarh-special.jpg"
    if slug=="pachmarhi-3-bhk-villa-pandav-green": pk.cover_image="tours/packages/pachmarhi-villa-pandav-green.jpg"
    pk.save()

# white label library
D = lambda n: Destination.objects.get(name=n)
for title, dest, f, ft in [
 ("Ex Indore | 2N / 3D Complete Tour (White Label)","Indore","white_label_itineraries/white-label-ex-indore-2n3d.pdf","pdf"),
 ("Ex Indore | 3N / 4D Complete Tour (White Label)","Indore","white_label_itineraries/white-label-ex-indore-3n4d.pdf","pdf"),
 ("Ex Indore | 5N / 6D Ujjain-Omkareshwar-Maheshwar-Mandu (White Label)","Mandu","white_label_itineraries/white-label-ex-indore-5n6d.pdf","pdf"),
 ("Ujjain-Omkareshwar-Maheshwar-Mandu-Indore 5N / 6D Itinerary & Quotation (Editable)","Ujjain","white_label_itineraries/ujjain-omkareshwar-maheshwar-mandu-indore-5n6d.docx","docx"),
 ("Indore-Omkareshwar-Ujjain 4N / 5D Itinerary & Quotation (Editable)","Indore","white_label_itineraries/indore-omkareshwar-ujjain-4n5d.docx","docx"),
 ("Pachmarhi-Madhai 2N / 3D Itinerary (Editable)","Pachmarhi","white_label_itineraries/pachmarhi-madhai-2n3d.docx","docx")]:
    WhiteLabelItinerary.objects.update_or_create(title=title, defaults=dict(destination=D(dest), file=f, file_type=ft, is_active=True))
print("DONE", TourPackage.objects.count(), WhiteLabelItinerary.objects.count())

for _p in TourPackage.objects.filter(tour_id__isnull=True).order_by("id"):
    _p.tour_id = _p.generate_tour_id(); _p.save(update_fields=["tour_id"])
