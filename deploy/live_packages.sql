-- MP Visit: package content update. Run in phpMyAdmin on database mpvisiti_mpvisit. Backup first.
START TRANSACTION;
UPDATE tours_tourpackage SET price_type='fixed', price='7900.00', compare_price=NULL, show_price=1, whatsapp_number='9669667615', overview='<p><strong>Jyotirlinga Darshan with Complimentary VIP Pass</strong> &ndash; Ujjain, Omkareshwar &amp; Indore, 2 Nights / 3 Days. Offer your guests a divine spiritual getaway with our best-selling Madhya Pradesh Jyotirlinga package.</p>
<p><strong>Special Benefit:</strong> Complimentary VIP / Sheeghra Darshan Pass at Ujjain &amp; Omkareshwar.</p>
<p><strong>Route:</strong> Indore &ndash; Ujjain &ndash; Omkareshwar &ndash; Indore</p>
<h4>Package Cost (Per Person)</h4>
<table class="table table-bordered"><thead><tr><th>Group Size</th><th>Rate (per person)</th></tr></thead><tbody>
<tr><td>2 Adults</td><td>&#8377;7,900 PP</td></tr><tr><td>4 Adults</td><td>&#8377;6,025 PP</td></tr><tr><td>6 Adults</td><td>&#8377;5,266 PP</td></tr></tbody></table>
<p><strong>Travel Agent Commission (TAC):</strong> &#8377;999 per person</p>', included='<ul><li>&#10003; Hotel stay (2 nights in Indore)</li><li>&#10003; Daily breakfast</li><li>&#10003; AC vehicle</li><li>&#10003; Sightseeing</li><li>&#10003; Pickup &amp; drop</li><li>&#10003; VIP darshan pass</li></ul>', excluded='<ul><li>&#10007; Air / Train fare</li><li>&#10007; Lunch &amp; Dinner</li><li>&#10007; Personal expenses</li><li>&#10007; Bhasma Aarti tickets</li></ul>', highlights='<ul><li>&#10003; 2 Jyotirlinga Darshan</li><li>&#10003; Complimentary VIP Pass at Ujjain &amp; Omkareshwar</li><li>&#10003; Comfortable AC transfers</li><li>&#10003; 2 Nights stay in Indore</li><li>&#10003; Daily breakfast</li><li>&#10003; Hassle-free arrangements</li></ul>', terms_and_conditions='<ul>

	<li>✓ 50 percent advance to be deposited at the time of booking confirmation</li>

	<li>✓ Balance 50 percent to be paid before 15 days from the tour start date</li>

	<li>✓ Check in and check out time as per hotel policy</li>

	<li>✓ All rates are per person</li>

	<li>✓ Rooms holding valid for 24 hours only</li>

	<li>✓ Rates applicable for Indian citizens only</li>

	<li>✓ Any amendment in booking will be charged Rs. 500 per person</li>

</ul>', offer_text='Complimentary VIP Pass at Ujjain & Omkareshwar | TAC Rs 999 per person', offer_image='' WHERE slug='ex-indore-2n-3d-complete-tour';
UPDATE tours_touritinerary SET title='Arrival Indore - Ujjain Mahakaleshwar Darshan - Stay in Indore', description='<p>Arrival at Indore, transfer to Ujjain for Mahakaleshwar Jyotirlinga darshan with complimentary VIP / Sheeghra Darshan pass. Overnight stay in Indore.</p>' WHERE day=1 AND package_id=(SELECT id FROM tours_tourpackage WHERE slug='ex-indore-2n-3d-complete-tour');
UPDATE tours_touritinerary SET title='Omkareshwar Jyotirlinga Darshan Excursion - Return Indore', description='<p>Excursion to Omkareshwar for Jyotirlinga darshan with VIP pass. Return to Indore for overnight stay.</p>' WHERE day=2 AND package_id=(SELECT id FROM tours_tourpackage WHERE slug='ex-indore-2n-3d-complete-tour');
UPDATE tours_touritinerary SET title='Indore Sightseeing - Departure Transfer', description='<p>Indore local sightseeing followed by departure transfer.</p>' WHERE day=3 AND package_id=(SELECT id FROM tours_tourpackage WHERE slug='ex-indore-2n-3d-complete-tour');
UPDATE tours_tourpackage SET price_type='fixed', price='14500.00', compare_price=NULL, show_price=1, whatsapp_number='9669667613', overview='<p>Explore the spiritual &amp; heritage wonders of Madhya Pradesh on this 3 Nights / 4 Days tour covering <strong>Ujjain, Omkareshwar, Maheshwar and Indore</strong> &ndash; a perfect blend of spirituality, heritage, culture and unforgettable experiences.</p>
<h4>Special B2B Package Rates (Per Person)</h4>
<table class="table table-bordered"><thead><tr><th>Group Size</th><th>Rate (per person)</th></tr></thead><tbody>
<tr><td>2 Adults</td><td>&#8377;14,500 PP</td></tr>
<tr><td>4 Adults</td><td>&#8377;11,500 PP</td></tr>
<tr><td>6 Adults</td><td>&#8377;10,500 PP</td></tr></tbody></table>
<p><em>Rates are subject to availability and applicable package terms. Please confirm inclusions and final rates at the time of booking.</em></p>', included='<ul>
<li>&#10003; 3-Star Hotel Accommodation</li>
<li>&#10003; Daily Breakfast &amp; Dinner</li>
<li>&#10003; Private Cab for the entire tour</li>
<li>&#10003; Sightseeing &amp; Local Assistance</li>
<li>&#10003; Complimentary Mineral Water</li>
</ul>', excluded='<ul>

    <li>&#10007; Airfare or train fare</li>

    <li>&#10007; Lunch</li>

    <li>&#10007; Personal expenses</li>

    <li>&#10007; Temple pooja or VIP darshan charges</li>

    <li>&#10007; Anything not mentioned in the Included section</li>

</ul>', highlights='<ul>
<li>&#10003; Ujjain &ndash; Seek blessings at Mahakaleshwar Jyotirlinga</li>
<li>&#10003; Omkareshwar &ndash; Experience the divine serenity of the Narmada</li>
<li>&#10003; Maheshwar &ndash; Magnificent ghats, historic forts &amp; Maheshwari handlooms</li>
<li>&#10003; Indore &ndash; Local cuisine, vibrant markets &amp; city attractions</li>
</ul>', terms_and_conditions='<ul>

    <li>&#10003; 50 percent advance to be deposited at the time of booking confirmation</li>

    <li>&#10003; Balance 50 percent before 15 days from tour start date</li>

    <li>&#10003; Check in and check out time as per hotel policy</li>

    <li>&#10003; All rates are per person</li>

    <li>&#10003; Rooms holding valid for 24 hours only</li>

    <li>&#10003; Rates applicable for Indian citizens only</li>

    <li>&#10003; Any amendment in booking will be charged Rs. 500 per person</li>

</ul>', offer_text='Special B2B Rates: 2 Adults Rs 14,500 | 4 Adults Rs 11,500 | 6 Adults Rs 10,500 (per person)', offer_image='tours/offers/MP_3N4D_Poster.png' WHERE slug='ex-indore-3n-4d-complete-tour';
INSERT INTO tours_tourpackage (itinerary_file,map_embed_url,tour_id,title,slug,cover_image,days,nights,price_type,price,compare_price,show_price,whatsapp_number,overview,included,excluded,highlights,terms_and_conditions,cancellation_policy,offer_text,offer_image,is_active,created_at) SELECT '','','MP-JABA-00001','Kanha & Bandhavgarh Wildlife Safari Special','kanha-bandhavgarh-wildlife-safari-special','tours/packages/EX-Indore_2N_3D.png',4,3,'fixed','32000.00',NULL,1,'9669667615','<p>Experience the thrill of the wild with an exciting jungle safari across two of Madhya Pradesh&rsquo;s most renowned tiger reserves &ndash; <strong>Kanha &amp; Bandhavgarh National Parks</strong>. Look out for the Royal Bengal Tiger, Barasingha, Leopard and other fascinating wildlife.</p><p><strong>Special Package Cost: &#8377;32,000 per person (based on 2 persons)</strong></p>','<ul><li>&#10003; 2 Jungle Safaris &ndash; 1 Bandhavgarh + 1 Kanha</li><li>&#10003; 4-Star Luxury Accommodation</li><li>&#10003; All Meals &ndash; Breakfast, Lunch &amp; Dinner</li><li>&#10003; Pickup &amp; Drop from Jabalpur</li><li>&#10003; Wildlife, Nature &amp; Adventure Experiences</li></ul>','<ul><li>&#10007; Airfare or train fare</li><li>&#10007; Personal expenses</li><li>&#10007; Camera fees and any extra safari</li><li>&#10007; Anything not mentioned in the Included section</li></ul>','<ul><li>&#10003; Two iconic tiger reserves in one journey</li><li>&#10003; Chance to spot Royal Bengal Tiger, Barasingha and Leopard</li></ul>','<ul><li>&#10003; Rate is per person, based on 2 persons</li><li>&#10003; Safari permits and sightings are subject to availability and forest conditions</li><li>&#10003; Package rates are subject to availability and final confirmation</li></ul>','<p>Cancellation as per package terms. Please confirm at the time of booking.</p>','Special Package Cost: Rs 32,000 per person (based on 2 persons)','',1,NOW(6) FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM tours_tourpackage WHERE slug='kanha-bandhavgarh-wildlife-safari-special');
INSERT IGNORE INTO tours_tourpackage_destinations (tourpackage_id,destination_id) SELECT p.id,d.id FROM tours_tourpackage p, tours_destination d WHERE p.slug='kanha-bandhavgarh-wildlife-safari-special' AND d.slug='jabalpur';
INSERT IGNORE INTO tours_tourpackage_destinations (tourpackage_id,destination_id) SELECT p.id,d.id FROM tours_tourpackage p, tours_destination d WHERE p.slug='kanha-bandhavgarh-wildlife-safari-special' AND d.slug='kanha-national-park';
INSERT IGNORE INTO tours_tourpackage_destinations (tourpackage_id,destination_id) SELECT p.id,d.id FROM tours_tourpackage p, tours_destination d WHERE p.slug='kanha-bandhavgarh-wildlife-safari-special' AND d.slug='bandhavgarh-national-park';
INSERT IGNORE INTO tours_tourpackage_activities (tourpackage_id,activity_id) SELECT p.id,a.id FROM tours_tourpackage p, tours_activity a WHERE p.slug='kanha-bandhavgarh-wildlife-safari-special' AND a.slug='jungle-safari';
INSERT IGNORE INTO tours_tourpackage_activities (tourpackage_id,activity_id) SELECT p.id,a.id FROM tours_tourpackage p, tours_activity a WHERE p.slug='kanha-bandhavgarh-wildlife-safari-special' AND a.slug='jeep-safari';
INSERT IGNORE INTO tours_tourpackage_activities (tourpackage_id,activity_id) SELECT p.id,a.id FROM tours_tourpackage p, tours_activity a WHERE p.slug='kanha-bandhavgarh-wildlife-safari-special' AND a.slug='canter-safari';
INSERT INTO tours_tourpackage (itinerary_file,map_embed_url,tour_id,title,slug,cover_image,days,nights,price_type,price,compare_price,show_price,whatsapp_number,overview,included,excluded,highlights,terms_and_conditions,cancellation_policy,offer_text,offer_image,is_active,created_at) SELECT '','','MP-PACH-00001','Pachmarhi 3 BHK Villa Stay - Pandav Green','pachmarhi-3-bhk-villa-pandav-green','tours/packages/EX-Indore_2N_3D.png',3,2,'fixed','9500.00',NULL,1,'9669667615','<p><strong>Your Perfect Getaway in the Queen of Satpura.</strong> Escape to nature, relax, reconnect &amp; rejuvenate at our spacious, private &amp; comfortable 3 BHK villa &ndash; ideal for couples and families.</p><p><strong>Package Cost: only &#8377;9,500 per person &ndash; valid for 6 persons.</strong></p><h4>Why Pandav Green?</h4><p>Lush green surroundings | Cool &amp; pleasant weather | Perfect for photography | Ideal for families &amp; groups</p><h4>Amenities</h4><p>AC rooms | Hot water 24x7 | Free WiFi | Ample parking | Power backup 24x7</p>','<ul><li>&#10003; 2 Night stay in 3 BHK Villa (3 bedrooms with attached bathrooms)</li><li>&#10003; Meal plan: Breakfast, Lunch &amp; Dinner</li><li>&#10003; All forest &amp; non-forest sightseeing</li><li>&#10003; All transfers &amp; taxes + toll, parking, driver allowance</li><li>&#10003; Spacious living room, modular kitchen, private sit-out &amp; garden area</li></ul>','<ul><li>&#10007; Airfare or train fare</li><li>&#10007; Personal expenses</li><li>&#10007; Anything not mentioned in the Included section</li></ul>','<ul><li>&#10003; Private 3 BHK villa with garden &amp; sit-out</li><li>&#10003; AC rooms, hot water 24x7, free WiFi, power backup</li><li>&#10003; Forest &amp; non-forest sightseeing included</li></ul>','<ul><li>&#10003; Valid for 6 persons</li><li>&#10003; Validity: November last week (weekdays only)</li></ul>','<p>Cancellation as per package terms. Please confirm at the time of booking.</p>','Only Rs 9,500 per person - valid for 6 persons','',1,NOW(6) FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM tours_tourpackage WHERE slug='pachmarhi-3-bhk-villa-pandav-green');
INSERT IGNORE INTO tours_tourpackage_destinations (tourpackage_id,destination_id) SELECT p.id,d.id FROM tours_tourpackage p, tours_destination d WHERE p.slug='pachmarhi-3-bhk-villa-pandav-green' AND d.slug='pachmarhi';
INSERT IGNORE INTO tours_tourpackage_activities (tourpackage_id,activity_id) SELECT p.id,a.id FROM tours_tourpackage p, tours_activity a WHERE p.slug='pachmarhi-3-bhk-villa-pandav-green' AND a.slug='nature-walks';
INSERT IGNORE INTO tours_tourpackage_activities (tourpackage_id,activity_id) SELECT p.id,a.id FROM tours_tourpackage p, tours_activity a WHERE p.slug='pachmarhi-3-bhk-villa-pandav-green' AND a.slug='forest-stay';
UPDATE tours_destination SET image='home/banner/central-india-wildlife-sagari-main.jpg' WHERE slug='kanha-national-park' AND (image='' OR image IS NULL);
UPDATE tours_destination SET image='home/banner/jeepsafribook.jpg' WHERE slug='bandhavgarh-national-park' AND (image='' OR image IS NULL);
UPDATE tours_destination SET image='destinations/satpura-national-park-1.jpg' WHERE slug='pachmarhi' AND (image='' OR image IS NULL);
COMMIT;
