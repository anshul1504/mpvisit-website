import os, glob
from django.core.files import File
from apps.tours.models import TourPackage, TourImage
from apps.cabs.models import Vehicle
for v in Vehicle.objects.all():
    short=v.short_description or ""
    if v.description and short and short.replace("<p>","").replace("</p>","").strip() in v.description:
        v.description=v.description.replace(short,"",1); v.save()
IMG=os.environ["MP_IMG2"]
n=0
for p in TourPackage.objects.all():
    if p.gallery_images.count()>=5: continue
    pool=[]
    if p.cover_image and os.path.exists(p.cover_image.path): pool.append(p.cover_image.path)
    for d in p.destinations.all():
        key=d.slug.split("-")[0]
        pool+=sorted(glob.glob(f"{IMG}/{key}_*.jpg"))
        for f in [d.image,d.gallery_image_1,d.gallery_image_2,d.gallery_image_3,d.gallery_image_4,d.gallery_image_5,d.gallery_image_6]:
            if f and os.path.exists(f.path): pool.append(f.path)
    # interleave by destination: already grouped; dedupe by file content size+name
    seen=set(); uniq=[]
    for x in pool:
        k=os.path.getsize(x)
        if k in seen: continue
        seen.add(k); uniq.append(x)
    # spread: take evenly across the pool
    want=min(6,len(uniq))
    if want<2: continue
    step=max(1,len(uniq)//want)
    pick=[uniq[i] for i in range(0,len(uniq),step)][:want]
    for k,x in enumerate(pick,1):
        ti=TourImage(); 
        with open(x,"rb") as fh: ti.image.save(f"{p.slug[:30]}-{k}.jpg",File(fh),save=True)
        p.gallery_images.add(ti)
    n+=1
print("packages with gallery",n)
