import os
from django.core.files import File
from django.utils.text import slugify
from apps.cabs.models import VehicleCategory, Vehicle, VehicleImage
IMG=os.environ["MP_IMG2"]; WA="919669667615"
CATS=[("Sedan","SED"),("SUV / MPV","SUV"),("Tempo Traveller","TTR"),("Mini Bus","BUS")]
cat={c:VehicleCategory.objects.get_or_create(code=code,defaults={"name":c,"slug":slugify(c)})[0] for c,code in CATS}
V=[
("Swift Dzire (Sedan)","Sedan",4,"2 large bags + 1 small bag","Airport transfers, city sightseeing, couples and small families","dzire_1","dzire_2","A comfortable AC sedan for up to 4 guests, ideal for airport transfers, city tours and outstation trips with an experienced driver."),
("Maruti Ertiga","SUV / MPV",6,"3 large bags + 2 small bags","Families, outstation tours, temple circuits","ertiga_1","ertiga_2","A spacious 6-7 seater AC MPV for families and small groups, popular for Ujjain, Omkareshwar and Pachmarhi circuits."),
("Toyota Innova Crysta","SUV / MPV",7,"4 large bags + 2 small bags","Premium family trips, outstation, wildlife tours","crysta_1",None,"A premium 7-seater AC MPV with extra legroom for long drives and wildlife tours. Innova Crysta is available on request with an upgrade charge."),
("Toyota Fortuner (SUV)","SUV / MPV",6,"3 large bags + 2 small bags","VIP travel, corporate guests, outstation","fort_1","fort_2","A premium SUV for VIP and corporate guests who want extra comfort on long journeys. Available on request."),
("Tempo Traveller (9-12 Seater)","Tempo Traveller",12,"Ample luggage space (rear boot and rack)","Large families, groups, pilgrimages, safari trips","tt_1",None,"A comfortable AC Tempo Traveller for groups of 9 to 12 guests, ideal for Jyotirlinga yatras, school and corporate trips."),
("Mini Bus (Group Travel)","Mini Bus",26,"Large luggage space","Large groups, weddings, corporate outings","bus_2",None,"A mini bus for large groups; seating and AC configuration vary by operator, so please confirm details when you enquire."),
]
n=0
for name,c,seats,lug,suit,i1,i2,desc in V:
    v,created=Vehicle.objects.get_or_create(slug=slugify(name)[:50],defaults=dict(category=cat[c],name=name,seating_capacity=seats,luggage_capacity=lug,ac_type="AC",
        suitable_for=suit,short_description=f"<p>{desc}</p>",description=f"<p>{desc}</p><p>Rates depend on route, number of days and season. Message us on WhatsApp with your travel dates and itinerary for an exact quote.</p>",
        inclusions="<ul><li>Experienced driver</li><li>Fuel included in package rates</li><li>Vehicle cleaning and maintenance</li></ul>",
        exclusions="<ul><li>Toll, parking and state taxes (as applicable)</li><li>Driver night allowance on outstation trips (as per route)</li><li>Entry tickets and personal expenses</li></ul>",
        terms_conditions="<p>Rates and availability are confirmed at the time of booking. Vehicle model may vary within the same category.</p>",
        cancellation_policy="<p>Free cancellation up to 48 hours before pickup. Later cancellations may be charged as per the booking terms.</p>",
        whatsapp_number=WA,show_price=False,driver_included=True,free_cancellation=True,fuel_policy="WITH_FUEL"))
    if created or not v.cover_image:
        with open(f"{IMG}/v_{i1}.jpg","rb") as fh: v.cover_image.save(f"{v.slug}.jpg",File(fh),save=True)
    if not v.images.exists():
        for k,i in enumerate([i1,i2],1):
            if i:
                with open(f"{IMG}/v_{i}.jpg","rb") as fh:
                    vi=VehicleImage(vehicle=v,is_primary=(k==1)); vi.image.save(f"{v.slug}-{k}.jpg",File(fh),save=True)
    n+=1
print("vehicles",Vehicle.objects.count())
