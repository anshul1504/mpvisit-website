import os, re, json, glob
from django.core.files import File
from django.utils.text import slugify
from apps.hotels.models import Hotel, City, HotelAmenity, HotelImage, HotelSuite
from apps.tours.models import Destination
from apps.frontend.models import Gallery
S=os.environ["MP_SCR"]; IMG=S+"/img2"; WA="919669667615"
data=json.load(open(S+"/mpt_final.json",encoding="utf8"))
CITY_FIX={"MPT Ujjaini":"Ujjain","MPT Kila Kothi":"Chanderi","MPT Hinglaj Resort":"Mandsaur","MPT Tana Bana":"Chanderi","MPT Vindhya Retreat":"Rewa","MPT Samrat Vikramaditya The Heritage":"Ujjain","MPT Tourist Motel":"Jhabua","MPT Highway Treat, Mandsaur":"Mandsaur","MPT Sarsi Island Resort, Bandhavgarh":"Bandhavgarh","MPT Wind N Waves Cottages, Bhopal":"Bhopal"}
DEST={"Bhopal":"bhopal","Sanchi":"sanchi","Pachmarhi":"pachmarhi","Ujjain":"ujjain","Mandu":"mandu","Orchha":"orchha","Gwalior":"gwalior","Khajuraho":"khajuraho","Omkareshwar":"omkareshwar","Maheshwar":"maheshwar","Kanha":"kanha-national-park","Bandhavgarh":"bandhavgarh-national-park","Pench":"pench-national-park","Panna":"panna-national-park","Jabalpur":"jabalpur","Bhedaghat":"bhedaghat","Tawa":"madhai","Madhai":"madhai","Hanuwantiya":"hanuwantiya-island","Sailani":"sailani-island","Chanderi":"chanderi","Shivpuri":"shivpuri","Amarkantak":"amarkantak","Chitrakoot":"chitrakoot","Maihar":"maihar"}
NEARBY={"Bhopal":["sanchi","bhimbetka","bhojpur"],"Sanchi":["bhopal","bhimbetka"],"Pachmarhi":["madhai","satpura-national-park"],"Tawa":["pachmarhi","satpura-national-park"],"Kanha":["bandhavgarh-national-park"],"Bandhavgarh":["kanha-national-park","panna-national-park"],"Pench":["satpura-national-park","kanha-national-park"],"Orchha":["gwalior","khajuraho"],"Khajuraho":["orchha","panna-national-park"],"Gwalior":["orchha","shivpuri"],"Ujjain":["omkareshwar","indore"],"Mandu":["maheshwar","omkareshwar"],"Maheshwar":["omkareshwar","mandu"],"Jabalpur":["bhedaghat","kanha-national-park"],"Bhedaghat":["jabalpur"],"Omkareshwar":["maheshwar","mandu"]}
def area_pool(city):
    slugs=[DEST.get(city)]+NEARBY.get(city,[])
    out=[]
    for sl in [x for x in slugs if x]:
        d=Destination.objects.filter(slug=sl).first()
        if not d: continue
        out+=sorted(glob.glob(f"{IMG}/{sl.split('-')[0]}_*.jpg"))
        for f in [d.image,d.gallery_image_1,d.gallery_image_2,d.gallery_image_3,d.gallery_image_4]:
            if f and os.path.exists(f.path): out.append(f.path)
    seen=set(); return [x for x in out if not (x in seen or seen.add(x))]
# wipe previous seeded hotels (demo list) and rebuild from the official MPT list
HotelImage.objects.all().delete(); Hotel.objects.all().delete()
am=HotelAmenity.objects.get_or_create(name="Booking assistance by MP Visit")[0]
n=0
for o in data:
    name=o["name"]
    city=CITY_FIX.get(name) or (name.split(",")[-1].strip() if "," in name else "Madhya Pradesh")
    city=re.sub(r"\s+"," ",city)
    c,_=City.objects.get_or_create(slug=slugify(city),defaults={"name":city})
    desc=o["desc"] or f"{name}, a Madhya Pradesh Tourism (MPT) hotel."
    m=re.search(r"\b(two|three|four|five|2|3|4|5)[ -]star",desc.lower()); stars={"two":2,"three":3,"four":4,"five":5}.get(m.group(1),int(m.group(1)) if m and m.group(1).isdigit() else 3) if m else 3
    nums=[int(x.replace(",","")) for x in re.findall(r"\d[\d,]{2,}",o["price"] or "")]
    nums=[x for x in nums if x>=200]
    h=Hotel(name=name,slug=slugify(name)[:50],city=c,star_rating=stars,whatsapp_number=WA,address=f"{city}, Madhya Pradesh",
        overview=f"<p>{desc}</p><p><em>Tariff on the Madhya Pradesh Tourism website: {o['price'] or 'on request'} per night (subject to season and room type). Message us on WhatsApp for the latest rates, availability and packages including this hotel.</em></p>",
        price_type="fixed" if nums else "on_request",starting_price=min(nums) if nums else None,
        pets_policy="on_request",children_policy="<p>Children are welcome. Extra bed or mattress is available on request at extra cost.</p>",
        cancellation_policy="<p>Cancellation terms depend on the season and room booked. We will confirm the exact policy before you pay.</p>",
        terms_conditions="<p>Check-in and check-out as per hotel policy. Government photo ID is required for all guests. Rates and availability are subject to change.</p>")
    with open(o["file"],"rb") as fh: h.cover_image.save(f"{h.slug}.jpg",File(fh),save=False)
    pref="HTL-"+c.slug[:4].upper()+"-"
    h.hotel_id=pref+str(Hotel.objects.filter(hotel_id__startswith=pref).count()+1).zfill(5)
    h.save(); h.amenities.add(am)
    with open(o["file"],"rb") as fh: HotelImage(hotel=h).image.save(f"{h.slug}-1.jpg",File(fh),save=False) if False else None
    # gallery: official photo first, then nearby area photos
    gal=[o["file"]]+area_pool(city)[:4]
    for k,p in enumerate(gal,1):
        with open(p,"rb") as fh:
            hi=HotelImage(hotel=h); hi.image.save(f"{h.slug}-{k}.jpg",File(fh),save=True)
    n+=1
print("MPT hotels",n,"cities",City.objects.count())
