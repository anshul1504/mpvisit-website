"""Generate deploy/live_new_packages.sql from the local DB (run: manage.py shell -c "exec(open(...).read())")."""
from apps.tours.models import TourPackage, Destination
from apps.frontend.models import WhiteLabelItinerary
NEW = ["ex-gwalior-6n7d-heritage-wildlife-tour","ex-bhopal-6n7d-sanchi-bhimbetka-pachmarhi-tour","ex-pipariya-pachmarhi-2n3d-getaway","pachmarhi-madhai-satpura-2n3d-tour","ex-jabalpur-kanha-bandhavgarh-4n5d-wildlife-tour","ex-ujjain-8n9d-madhya-pradesh-grand-tour","ujjain-omkareshwar-mandu-indore-5n6d-circuit","indore-omkareshwar-ujjain-4n5d-jyotirlinga-tour"]
q = lambda s: "'" + str(s).replace("\\","\\\\").replace("'","''") + "'"
o = ["-- MPVisit: 8 new packages + white-label files + images. Run in phpMyAdmin on `mpvisiti_mpvisit`. Safe to re-run (guarded).","-- BACK UP THE DATABASE FIRST (phpMyAdmin > Export).","START TRANSACTION;"]
for slug in NEW:
    p = TourPackage.objects.get(slug=slug); pre = p.tour_id.rsplit("-",1)[0]
    tid = f"CONCAT('{pre}-',LPAD(1+IFNULL((SELECT MAX(CAST(SUBSTRING_INDEX(t.tour_id,'-',-1) AS UNSIGNED)) FROM tours_tourpackage t WHERE t.tour_id LIKE '{pre}-%'),0),5,'0'))"
    price = f"'{p.price:.2f}'" if p.price else "NULL"
    o.append("INSERT INTO tours_tourpackage (itinerary_file,map_embed_url,tour_id,title,slug,cover_image,days,nights,price_type,price,compare_price,show_price,whatsapp_number,overview,included,excluded,highlights,terms_and_conditions,cancellation_policy,offer_text,offer_image,is_active,created_at) SELECT "
      f"{q(p.itinerary_file.name)},'',{tid},{q(p.title)},{q(p.slug)},{q(p.cover_image.name)},{p.days},{p.nights},{q(p.price_type)},{price},NULL,{int(p.show_price)},{q(p.whatsapp_number)},{q(p.overview)},{q(p.included)},{q(p.excluded)},{q(p.highlights)},{q(p.terms_and_conditions)},{q(p.cancellation_policy)},{q(p.offer_text)},{q(p.offer_image.name)},1,NOW(6) FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM tours_tourpackage WHERE slug={q(slug)});")
    for d in p.destinations.all(): o.append(f"INSERT IGNORE INTO tours_tourpackage_destinations (tourpackage_id,destination_id) SELECT p.id,d.id FROM tours_tourpackage p, tours_destination d WHERE p.slug={q(slug)} AND d.slug={q(d.slug)};")
    for a in p.activities.all(): o.append(f"INSERT IGNORE INTO tours_tourpackage_activities (tourpackage_id,activity_id) SELECT p.id,a.id FROM tours_tourpackage p, tours_activity a WHERE p.slug={q(slug)} AND a.slug={q(a.slug)};")
    for it in p.itineraries.all(): o.append(f"INSERT INTO tours_touritinerary (package_id,day,title,description) SELECT p.id,{it.day},{q(it.title)},{q(it.description)} FROM tours_tourpackage p WHERE p.slug={q(slug)} AND NOT EXISTS (SELECT 1 FROM tours_touritinerary x WHERE x.package_id=p.id AND x.day={it.day});")
# files for already-live packages
for slug in ["ex-indore-2n-3d-complete-tour","ex-indore-3n-4d-complete-tour","kanha-bandhavgarh-wildlife-safari-special","pachmarhi-3-bhk-villa-pandav-green"]:
    p = TourPackage.objects.get(slug=slug); sets=[]
    if p.itinerary_file: sets.append(f"itinerary_file=IF(itinerary_file='' OR itinerary_file IS NULL,{q(p.itinerary_file.name)},itinerary_file)")
    if p.offer_image: sets.append(f"offer_image=IF(offer_image='' OR offer_image IS NULL,{q(p.offer_image.name)},offer_image)")
    if slug in ("kanha-bandhavgarh-wildlife-safari-special","pachmarhi-3-bhk-villa-pandav-green"): sets.append(f"cover_image=IF(cover_image LIKE 'tours/packages/EX-Indore%',{q(p.cover_image.name)},cover_image)")
    if sets: o.append(f"UPDATE tours_tourpackage SET {', '.join(sets)} WHERE slug={q(slug)};")
for d in Destination.objects.filter(image__startswith="destinations/").exclude(slug__in=["indore","ujjain","omkareshwar","maheshwar"]):
    if d.image.name in ("destinations/gwalior.jpg","destinations/orchha.jpg","destinations/panna.jpg","destinations/bhopal.jpg","destinations/sanchi.jpg","destinations/bhimbetka.jpg","destinations/bhojpur.jpg","destinations/mandu.jpg","destinations/madhai.jpg","destinations/bhedaghat.jpg"):
        o.append(f"UPDATE tours_destination SET image={q(d.image.name)} WHERE slug={q(d.slug)} AND (image='' OR image IS NULL);")
for w in WhiteLabelItinerary.objects.all():
    o.append(f"INSERT INTO frontend_whitelabelitinerary (title,destination_id,file,file_type,is_active,created_at) SELECT {q(w.title)},(SELECT id FROM tours_destination WHERE slug={q(w.destination.slug)}),{q(w.file.name)},{q(w.file_type)},1,NOW(6) FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM frontend_whitelabelitinerary WHERE title={q(w.title)});")
o.append("COMMIT;")
open("deploy/live_new_packages.sql","w",encoding="utf-8").write("\n".join(o)+"\n"); print(len(o),"statements")
