"""Builds deploy/live_content.sql (hotels, blog, activities, vehicles, destinations, galleries) from the local DB,
plus deploy/media_manifest.txt. Natural-key based and guarded, so it is safe to re-run and does not depend on local ids.
Run: manage.py shell -c "exec(open('scripts_make_live_content.py',encoding='utf8').read())" """
import datetime, decimal
from django.db import models
from django.utils import timezone
from apps.hotels.models import City, HotelAmenity, Hotel, HotelImage
from apps.blog.models import Category, Tag, Blog
from apps.activities.models import ActivityLocation, ActivityCategory, Activity
from apps.cabs.models import VehicleCategory, Vehicle, VehicleImage
from apps.tours.models import Destination, DestinationGallery, TourImage, TourPackage
from apps.frontend.models import Gallery

def q(v):
    if v is None: return "NULL"
    if isinstance(v, bool): return "1" if v else "0"
    if isinstance(v, (int, float, decimal.Decimal)): return str(v)
    if isinstance(v, datetime.datetime):
        if timezone.is_aware(v): v = v.astimezone(datetime.timezone.utc).replace(tzinfo=None)
        return "'" + v.strftime("%Y-%m-%d %H:%M:%S.%f") + "'"
    return "'" + str(v).replace("\\", "\\\\").replace("'", "''") + "'"

NK = {City: "slug", HotelAmenity: "name", Hotel: "slug", Category: "slug", Tag: "slug", Blog: "slug",
      ActivityLocation: "slug", ActivityCategory: "slug", Activity: "slug", VehicleCategory: "slug", Vehicle: "slug",
      Destination: "slug", TourPackage: "slug", TourImage: "image"}
files = set()
out = ["-- MP Visit live content: hotels, blog, activities, vehicles, destinations, gallery.",
       "-- 1) BACK UP the database (phpMyAdmin > Export).  2) Deploy the new code and run `python manage.py migrate` FIRST.",
       "-- 3) Run this file in phpMyAdmin on `mpvisiti_mpvisit`.  Safe to re-run: every row is guarded by its slug/name.",
       "SET NAMES utf8mb4;", "START TRANSACTION;"]

def fval(obj, f):
    v = getattr(obj, f.attname)
    if isinstance(f, models.FileField):
        v = obj.__dict__.get(f.attname) or ""
        if v: files.add(str(v))
        return q(str(v))
    return q(v)

def fk_sub(f, obj):
    rel = getattr(obj, f.name)
    if rel is None: return "NULL"
    k = NK[type(rel)]
    return f"(SELECT id FROM {type(rel)._meta.db_table} WHERE {k}={q(getattr(rel, k))} LIMIT 1)"

def cols_vals(obj, skip=()):
    cols, vals = [], []
    for f in obj._meta.concrete_fields:
        if f.primary_key or f.name in skip: continue
        cols.append(f.column)
        if isinstance(f, models.ForeignKey):
            vals.append(fk_sub(f, obj))
        elif isinstance(f, models.DateTimeField) and f.auto_now_add:
            vals.append(q(getattr(obj, f.attname)))
        else:
            vals.append(fval(obj, f))
    return cols, vals

def insert_guarded(obj, override=None):
    t = obj._meta.db_table; k = NK[type(obj)]
    cols, vals = cols_vals(obj)
    if override:
        for c, v in override.items(): vals[cols.index(c)] = v
    if type(obj) is Blog: vals[cols.index("author_id")] = "NULL"
    out.append(f"INSERT INTO {t} ({','.join(cols)}) SELECT {','.join(vals)} FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM {t} WHERE {k}={q(getattr(obj, k))});")

def m2m(obj, field_name):
    f = obj._meta.get_field(field_name); rel = f.related_model
    t = f.m2m_db_table(); a = f.m2m_column_name(); b = f.m2m_reverse_name()
    for r in getattr(obj, field_name).all():
        out.append(f"INSERT IGNORE INTO {t} ({a},{b}) SELECT x.id,y.id FROM {obj._meta.db_table} x, {rel._meta.db_table} y WHERE x.{NK[type(obj)]}={q(getattr(obj, NK[type(obj)]))} AND y.{NK[rel]}={q(getattr(r, NK[rel]))};")

def child_insert(obj, parent_field, file_field):
    t = obj._meta.db_table; parent = getattr(obj, parent_field); pt = type(parent)._meta.db_table; pk = NK[type(parent)]
    cols, vals = cols_vals(obj)
    fname = str(obj.__dict__.get(file_field) or "")
    out.append(f"INSERT INTO {t} ({','.join(cols)}) SELECT {','.join(vals)} FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM {t} c JOIN {pt} p ON p.id=c.{parent_field}_id WHERE p.{pk}={q(getattr(parent, pk))} AND c.{file_field}={q(fname)});")

# ---- hotels
for o in City.objects.all(): insert_guarded(o)
for o in HotelAmenity.objects.all(): insert_guarded(o)
for h in Hotel.objects.all():
    pre = h.hotel_id.rsplit("-", 1)[0]
    hid = f"CONCAT('{pre}-',LPAD(1+IFNULL((SELECT MAX(CAST(SUBSTRING_INDEX(t.hotel_id,'-',-1) AS UNSIGNED)) FROM hotels_hotel t WHERE t.hotel_id LIKE '{pre}-%'),0),5,'0'))"
    insert_guarded(h, {"hotel_id": hid})
for h in Hotel.objects.all():
    m2m(h, "amenities")
    for i in h.images.all(): child_insert(i, "hotel", "image")
# ---- blog
for o in Category.objects.all(): insert_guarded(o)
for o in Tag.objects.all(): insert_guarded(o)
for b in Blog.objects.all(): insert_guarded(b)
for b in Blog.objects.all(): m2m(b, "tags")
# ---- activities
for o in ActivityLocation.objects.all(): insert_guarded(o)
for o in ActivityCategory.objects.all(): insert_guarded(o)
for a in Activity.objects.all(): insert_guarded(a)
for a in Activity.objects.all(): m2m(a, "locations"); m2m(a, "categories")
# ---- vehicles
for o in VehicleCategory.objects.all(): insert_guarded(o)
for v in Vehicle.objects.all(): insert_guarded(v)
for i in VehicleImage.objects.all(): child_insert(i, "vehicle", "image")
# ---- destinations: insert missing, fill empty fields on existing
for d in Destination.objects.all():
    insert_guarded(d)
    sets = []
    for f in d._meta.concrete_fields:
        if f.primary_key or f.name in ("slug", "name", "created_at", "is_active"): continue
        v = fval(d, f)
        if v in ("''", "NULL"): continue
        sets.append(f"{f.column}=IF({f.column} IS NULL OR {f.column}='',{v},{f.column})")
    if sets: out.append(f"UPDATE tours_destination SET {', '.join(sets)} WHERE slug={q(d.slug)};")
for g in DestinationGallery.objects.all(): child_insert(g, "destination", "image")
# ---- package galleries (packages themselves come from live_new_packages.sql / already live)
for ti in TourImage.objects.all():
    files.add(str(ti.image))
    out.append(f"INSERT INTO tours_tourimage (image) SELECT {q(str(ti.image))} FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM tours_tourimage WHERE image={q(str(ti.image))});")
for p in TourPackage.objects.all():
    m2m(p, "gallery_images")
# ---- site gallery
for g in Gallery.objects.all():
    insert_guarded_g = None
    cols, vals = cols_vals(g)
    out.append(f"INSERT INTO frontend_gallery ({','.join(cols)}) SELECT {','.join(vals)} FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM frontend_gallery WHERE image={q(str(g.image))});")
    out.append(f"UPDATE frontend_gallery SET location={q(g.location)}, is_active={q(g.is_active)} WHERE image={q(str(g.image))};")
out.append("COMMIT;")
open("deploy/live_content.sql", "w", encoding="utf-8").write("\n".join(out) + "\n")
files = {f for f in files if f}
# package covers / itineraries / white-label files for the packages SQL
for p in TourPackage.objects.all():
    for f in (p.cover_image, p.itinerary_file, p.offer_image):
        if f: files.add(str(f))
from apps.frontend.models import WhiteLabelItinerary
for w in WhiteLabelItinerary.objects.all():
    if w.file: files.add(str(w.file))
open("deploy/media_manifest.txt", "w", encoding="utf-8").write("\n".join(sorted(files)) + "\n")
print(len(out), "statements;", len(files), "media files")
