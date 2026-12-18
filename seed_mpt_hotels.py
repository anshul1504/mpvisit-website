# Rebuilds Hotel table from the official MPT API data (props.json) with the 5 real photos of each property.
# Needs env MP_SCR (scratchpad) containing props.json and mpt3/<uuid>_<n>.png
import os, re, json, io
from PIL import Image
from django.core.files.base import ContentFile
from django.utils.text import slugify
from apps.hotels.models import Hotel, City, HotelAmenity, HotelImage
S=os.environ["MP_SCR"]; WA="919669667615"
data=json.load(open(S+"/props.json",encoding="utf8"))
def jpg(path):
    im=Image.open(path).convert("RGB")
    if im.width>1600: im=im.resize((1600,int(im.height*1600/im.width)),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,"JPEG",quality=86); return ContentFile(b.getvalue())
HotelImage.objects.all().delete(); Hotel.objects.all().delete()
am=HotelAmenity.objects.get_or_create(name="Booking assistance by MP Visit")[0]
n=0
for o in data:
    city=re.sub(r"\s+"," ",o["city_name"]).strip()
    name=re.sub(r"[\s,]+$","",re.sub(r"\s+"," ",o["property_name"])).strip()
    if city.lower() not in name.lower(): name=f"{name}, {city}"
    files=[f"{S}/mpt3/{o['uuid']}_{i}.png" for i in range(len(o["property_image"]))]
    files=[f for f in files if os.path.exists(f) and os.path.getsize(f)>1000]
    if not files: print("no images",name); continue
    c,_=City.objects.get_or_create(slug=slugify(city),defaults={"name":city})
    desc=(o.get("description") or "").strip() or f"<p>{name}, a Madhya Pradesh Tourism (MPT) property.</p>"
    try: stars=max(1,min(5,int(o.get("rating") or 3)))
    except: stars=3
    nums=[int(x.replace(",","")) for x in re.findall(r"\d[\d,]{2,}",o.get("price_range") or "")]
    nums=[x for x in nums if x>=200]
    base=slugify(name)[:44]; slug=base; k=1
    while Hotel.objects.filter(slug=slug).exists(): k+=1; slug=f"{base}-{k}"
    h=Hotel(name=name,slug=slug,city=c,star_rating=stars,whatsapp_number=WA,address=f"{city}, Madhya Pradesh",
        overview=desc+"<p><em>Rates depend on season and room type. Message us on WhatsApp for the latest tariff, availability and packages including this hotel.</em></p>",
        price_type="fixed" if nums else "on_request",starting_price=min(nums) if nums else None,
        pets_policy="on_request",children_policy="<p>Children are welcome. Extra bed or mattress is available on request at extra cost.</p>",
        cancellation_policy="<p>Cancellation terms depend on the season and room booked. We will confirm the exact policy before you pay.</p>",
        terms_conditions="<p>Check-in and check-out as per hotel policy. Government photo ID is required for all guests. Rates and availability are subject to change.</p>")
    h.cover_image.save(f"{slug}.jpg",jpg(files[0]),save=False)
    pref="HTL-"+c.slug[:4].upper()+"-"
    h.hotel_id=pref+str(Hotel.objects.filter(hotel_id__startswith=pref).count()+1).zfill(5)
    h.save(); h.amenities.add(am)
    for j,f in enumerate(files,1):
        hi=HotelImage(hotel=h); hi.image.save(f"{slug}-{j}.jpg",jpg(f),save=True)
    n+=1
print("MPT hotels",n,"cities",City.objects.count(),"images",HotelImage.objects.count())
