# MP Visit live deploy - exact order

0. Backup: phpMyAdmin > mpvisiti_mpvisit > Export (Quick, SQL).  Also keep a copy of /home/mpvisiti/mpvisit_app.
1. Media is already uploaded to /home/mpvisiti/mpvisit_app/media (hotels, blog, activities, gallery, transport, destinations, tours...).
2. Code: the new code is staged as /home/mpvisiti/mpvisit_app/mpvisit_code_latest.zip (not extracted).
   cPanel > Terminal (or Setup Python App > "Enter to the virtual environment"):
       cd ~/mpvisit_app
       cp -r . ../mpvisit_app_backup_$(date +%F)          # optional safety copy
       unzip -o mpvisit_code_latest.zip                    # never overwrites .env / media (they are not in the zip)
       source ~/virtualenv/mpvisit_app/*/bin/activate      # path shown in Setup Python App
       pip install -r requirements.txt
       python manage.py migrate                            # adds new columns/tables (blog 0005, cabs 0007, hotels 0012, tours 0020, activities 0004, frontend 0018)
       python manage.py collectstatic --noinput
3. Data (phpMyAdmin > mpvisiti_mpvisit > Import), in this order:
       deploy/live_new_packages.sql   (8 new packages, white-label files)
       deploy/live_content.sql        (64 hotels, 22 blogs, 41 activities, 6 vehicles, destinations, galleries)
   Both are guarded (re-runnable): rows are matched by slug/name and never duplicated.
4. Restart: Setup Python App > Restart  (or: touch ~/mpvisit_app/tmp/restart.txt)
5. Check: / , /tours/packages/ , /hotels/ , /activities/ , /transport/ , /blog/ , /pages/gallery/ , /pages/contact/
Rollback: restore the DB export and the copied folder.
