import os, glob
from django.core.files import File
from django.utils.text import slugify
from apps.activities.models import Activity, ActivityLocation, ActivityCategory
from apps.tours.models import Destination
from apps.frontend.models import Gallery
IMG=os.environ["MP_IMG2"]
WA="919669667615"
LOC={"ujjain":"Ujjain","omkareshwar":"Omkareshwar","maheshwar":"Maheshwar","mandu":"Mandu","indore":"Indore","bhopal":"Bhopal","sanchi":"Sanchi","bhimbetka":"Bhimbetka","pachmarhi":"Pachmarhi","satpura-national-park":"Satpura","kanha-national-park":"Kanha","bandhavgarh-national-park":"Bandhavgarh","pench-national-park":"Pench","bhedaghat":"Bhedaghat","gwalior":"Gwalior","orchha":"Orchha","khajuraho":"Khajuraho","panna-national-park":"Panna"}
SEAS={"S":"Summer (Apr-Jun)","M":"Monsoon (Jul-Sep)","W":"Winter (Oct-Mar)","A":"All Season"}
SEASON_NOTE={"S":"summer","M":"the monsoon","W":"winter","A":"every season"}
# (title, loc, category, seasons, text)
A=[
("Mahakaleshwar Temple Darshan & Bhasma Aarti","ujjain","Spiritual","A","Darshan at Mahakaleshwar, one of the twelve Jyotirlingas, with the famous early-morning Bhasma Aarti (advance registration required)."),
("Shipra Ghat Evening Aarti","ujjain","Spiritual","A","Attend the lamp-lit evening aarti on the Ram Ghat of the Shipra river."),
("Ujjain Temple Circuit: Kal Bhairav, Harsiddhi & Sandipani Ashram","ujjain","Heritage","A","A guided half-day circuit of Ujjain's main temples and the ashram where Krishna is said to have studied."),
("Omkareshwar Jyotirlinga Darshan & Parikrama","omkareshwar","Spiritual","WMS","Darshan at the Omkareshwar Jyotirlinga and the island parikrama on the Narmada; the river is full and lush in the monsoon and winter."),
("Narmada Boat Ride at Omkareshwar","omkareshwar","Nature","WM","Boat ride around Mandhata island with views of the temples and ghats."),
("Narmada Aarti at Maheshwar Ghat","maheshwar","Spiritual","A","Evening aarti and diyas at the Ahilya Ghat below Maheshwar Fort."),
("Maheshwari Handloom Visit & Fort Walk","maheshwar","Heritage","W","Walk through Ahilya Fort and visit the weavers who make the famous Maheshwari sarees."),
("Mandu Fort Heritage Walk","mandu","Heritage","WM","Explore Jahaz Mahal, Hindola Mahal, Hoshang Shah's tomb and Roopmati Pavilion on a guided circuit; the plateau is greenest in the monsoon."),
("Mandu Sunset at Roopmati Pavilion","mandu","Nature","WM","Watch the sun set over the Nimar plain from Roopmati Pavilion."),
("Indore Sarafa Night Food Walk","indore","Food & Culture","A","Sample poha-jalebi, bhutte ka kees, garadu and more at the Sarafa night market and 56 Dukan."),
("Rajwada & Lal Bagh Palace Visit","indore","Heritage","A","Visit the Holkar-era Rajwada and Lal Bagh Palace, the main heritage sights of Indore."),
("Upper Lake Boating in Bhopal","bhopal","Nature","WMS","Boating on the Upper Lake with views of the Bhopal skyline."),
("Taj-ul-Masajid & Old Bhopal Walk","bhopal","Heritage","W","A walk through the old city, bazaars and the Taj-ul-Masajid mosque."),
("Van Vihar National Park Visit","bhopal","Wildlife","WS","Drive through Van Vihar on the lake shore to see deer, tigers and other wildlife in a natural setting."),
("Sanchi Stupa Guided Tour","sanchi","Heritage","A","A guided tour of the Great Stupa, its toranas and the monastery ruins, a UNESCO World Heritage Site."),
("Bhimbetka Rock Shelters Tour","bhimbetka","Heritage","WM","Visit the prehistoric rock painting shelters near Bhopal, easy to combine with Sanchi."),
("Pandav Caves & Jata Shankar Cave Temple Trek","pachmarhi","Adventure","WMS","Short trek to the Pandav Caves and Jata Shankar, a natural cave shrine."),
("Dhoopgarh Sunset Point","pachmarhi","Nature","A","Drive to Dhoopgarh, the highest point in the Satpura range, for sunset views."),
("Bee Falls & Apsara Vihar","pachmarhi","Nature","M","Waterfall visit and a refreshing dip; at its best in and just after the monsoon."),
("Pachmarhi Gypsy Jungle Safari","pachmarhi","Wildlife","WS","Gypsy safari through the forests around Pachmarhi in the dry season."),
("Satpura Jeep Safari","satpura-national-park","Wildlife","WS","Morning and evening jeep safaris in Satpura Tiger Reserve (core zone open October to June)."),
("Satpura Boat & Canoe Safari on the Denwa","satpura-national-park","Wildlife","WS","A quiet boat or canoe safari on the Denwa backwaters, for birds and animals at the water's edge."),
("Satpura Walking Safari","satpura-national-park","Adventure","WS","Guided walking safaris in the buffer zone, one of the few reserves that allow this."),
("Kanha Jeep Safari","kanha-national-park","Wildlife","WS","Early morning and afternoon safaris in Kanha's Kanha, Mukki and Sarhi zones (core zone closed July to September)."),
("Kanha Night Safari (Buffer Zone)","kanha-national-park","Wildlife","WS","Night drives in the buffer zone for nocturnal wildlife (subject to forest department rules)."),
("Kanha Monsoon Buffer-Zone Nature Drive","kanha-national-park","Nature","M","In the monsoon the core zone is closed; buffer-zone drives and village walks show a lush green Kanha."),
("Bandhavgarh Jeep Safari","bandhavgarh-national-park","Wildlife","WS","Tiger safaris in the Tala, Magdhi and Khitauli zones (core zone open October to June)."),
("Bandhavgarh Fort Trek","bandhavgarh-national-park","Heritage","WS","Visit the ancient fort and cave shrines on the plateau above the park, with permission from the forest department."),
("Pench Jeep Safari","pench-national-park","Wildlife","WS","Safaris through teak forests from the Turia and Karmajhiri gates."),
("Marble Rocks Boat Ride at Bhedaghat","bhedaghat","Nature","WM","Glide between towering white marble cliffs on the Narmada; moonlit boating on full-moon nights."),
("Dhuandhar Falls & Cable Car","bhedaghat","Nature","MW","See the 'smoke cascade' of Dhuandhar Falls, strongest in and after the monsoon."),
("Gwalior Fort & Man Mandir Palace Tour","gwalior","Heritage","W","Climb to the great hill fort with its palaces, Teli ka Mandir and Sas-Bahu temples."),
("Gwalior Sound & Light Show","gwalior","Heritage","WS","An evening sound-and-light show narrating the history of Gwalior Fort."),
("Jai Vilas Palace Museum Visit","gwalior","Heritage","A","Visit the Scindia palace and museum with its chandeliers and silver train."),
("Orchha Palaces & Chhatris Walk","orchha","Heritage","W","Explore Raja Mahal, Jahangir Mahal, Chaturbhuj Temple and the cenotaphs on the Betwa."),
("Betwa River Rafting at Orchha","orchha","Adventure","MW","Easy rafting on the Betwa when the river has water, from monsoon into early winter."),
("Ram Raja Temple Aarti, Orchha","orchha","Spiritual","A","Attend the aarti at the Ram Raja Temple, where Ram is worshipped as king."),
("Khajuraho Temples Guided Tour","khajuraho","Heritage","W","A guided walk through the Western Group of temples, a UNESCO World Heritage Site."),
("Khajuraho Sound & Light Show","khajuraho","Heritage","WS","Evening show telling the story of the Chandela dynasty and the temples."),
("Panna Jeep Safari","panna-national-park","Wildlife","WS","Tiger and wildlife safaris in Panna National Park and the Ken river gorge (core zone open October to June)."),
("Raneh Falls & Ken Gharial Sanctuary","panna-national-park","Nature","MW","Visit the colourful canyon of Raneh Falls and the Ken Gharial Sanctuary."),
]
def pool(slug):
    out=[]
    key=slug.split("-")[0]
    out+=sorted(glob.glob(f"{IMG}/{key}_*.jpg"))
    d=Destination.objects.filter(slug=slug).first()
    if d:
        for f in [d.image,d.gallery_image_1,d.gallery_image_2,d.gallery_image_3,d.gallery_image_4,d.gallery_image_5,d.gallery_image_6]:
            if f and os.path.exists(f.path): out.append(f.path)
    seen=set(); return [x for x in out if not (x in seen or seen.add(x))]
cats={}; locs={}
for t,l,c,s,txt in A:
    cat=cats.setdefault(c,ActivityCategory.objects.get_or_create(slug=slugify(c),defaults={"name":c})[0])
    loc=locs.setdefault(l,ActivityLocation.objects.get_or_create(slug=l,defaults={"name":LOC[l]})[0])
    scats=[]
    for ch in ("A" if "A" in s else s):
        name=SEAS[ch]; scats.append(ActivityCategory.objects.get_or_create(slug=slugify(name),defaults={"name":name})[0])
    seasons=", ".join(SEASON_NOTE[ch] for ch in ("A" if "A" in s else s))
    a,created=Activity.objects.get_or_create(slug=slugify(t)[:50],defaults={"title":t,"whatsapp_number":WA,"short_description":txt,"description":txt+f"\n\nBest season: {seasons}. Timings, entry fees and permits can change; message us on WhatsApp and we will confirm current details and include this in your itinerary."})
    if created or not a.cover_image:
        imgs=pool(l); idx=sum(1 for x in A[:A.index((t,l,c,s,txt))] if x[1]==l)
        if imgs:
            with open(imgs[idx%len(imgs)],"rb") as fh: a.cover_image.save(f"{a.slug}.jpg",File(fh),save=False)
    a.save(); a.locations.add(loc); a.categories.add(cat, *scats)
print("activities", Activity.objects.count())
