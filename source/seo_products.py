"""Product-type photo pages (/product-photos/<slug>/). Added Dec 2026.
Each page gives advice that is specific to that kind of product: how to shoot it so the cutout is clean, where
cutouts go wrong and how to fix them, which settings to use, and marketplace notes that were checked on their
official pages (see seo_platforms.CHECKED). Body format is the same as guides.py: [(heading, [paragraph | [list]])].
img: the site's own sample photo of that kind of product, or None when the site has no matching photo."""

PRODUCTS = [
 {'slug': 'jewelry', 'name': 'Jewelry', 'h1': 'Jewelry photo background removal',
  'title': 'Jewelry Photo Background Removal: Rings, Chains, Earrings',
  'desc': 'Remove the background from jewelry photos: how to shoot rings, chains and earrings for a clean cutout, fix thin chains, and pick white or gray.',
  'lead': 'Jewelry is small, shiny and full of thin parts, which makes it one of the hardest products to cut out. These steps help you get clean edges on rings, chains and earrings.',
  'body': [
   ('Shoot it so the cutout is clean', [[
     'Use a plain background that is darker or lighter than the piece: gray card for gold and silver, white for dark stones.',
     'Diffuse the light. A sheet of white paper between the window and the piece turns hard glare into soft highlights.',
     'Get close but not too close. Fill about half the frame on the phone, then let the editor scale the piece up. Phone close-ups often blur at the edges.',
     'Use a stand or putty for rings and earrings so they stand up, and hide the stand behind the piece.',
     'Lay chains in a smooth curve with gaps between links and the background, not in a tight pile.']]),
   ('Where cutouts go wrong, and how to fix them', [[
     'Thin chains disappear: shoot them on a strongly contrasting color, then use the Restore brush with a small size to paint missing links back.',
     'Background shows through gaps, such as the hole in a ring or the space inside a hoop: zoom in and use the Erase brush to clear it.',
     'Reflections of your room in polished metal: change your angle or put white card around the piece before shooting. The cutout cannot remove a reflection on the metal itself.',
     'Stones look gray on white: they are reflecting the background. Shoot on white so they reflect white.']]),
   ('Settings that work', [
     'For marketplaces, pick white, Square 1:1 and a Product size of about 80%. Leave Soft shadow on for rings and pendants that sit on a surface; turn it off for floating earrings.',
     'For your own store, a soft gray or warm beige background often shows metal better than white. Use the custom color picker and keep the same color for every piece.']),
   ('Marketplace notes', [[
     'eBay says white backgrounds are generally best but that a darker background may suit shiny items such as jewelry.',
     'Google Shopping wants the product to fill 75 to 90% of the image, so do not leave a tiny ring in a big white square.',
     'Etsy shows transparent PNGs on black, so always download jewelry cutouts with a background for Etsy. Etsy also asks for one unedited photo of most items, so keep one original photo in the listing.']])],
  'faq': [('Can a background remover handle thin chains?', 'Usually, if the chain stands out clearly from the background. Very fine chains can lose links; the Restore brush paints them back.'),
          ('White or black background for jewelry?', 'White for most marketplaces. For your own shop, gray or a dark color can make silver and diamonds stand out more.')],
  'img': 'ring', 'platforms': ['ebay', 'google-shopping', 'etsy', 'poshmark']},

 {'slug': 'watches', 'name': 'Watches', 'h1': 'Watch photo background removal',
  'title': 'Watch Photo Background Removal: Clean Cutouts of Watches',
  'desc': 'Make clean watch product photos: shoot at 10:10, control glare on the crystal, cut out straps and links cleanly, and export on white or a dark color.',
  'lead': 'A good watch photo shows the dial clearly with no glare, the strap in a neat curve and clean edges between the links. Here is how to shoot and cut out watches.',
  'body': [
   ('Set up the shot', [[
     'Set the hands to about 10:10. It frames the logo and looks balanced, which is why watch brands use it.',
     'Close the strap and stand the watch on its side, or lay it flat with the strap in a gentle curve.',
     'Put the light to one side and a white card on the other side. Move them until the crystal shows no bright spot over the dial.',
     'Shoot straight at the dial for the main image, then add side shots of the crown, the case back and the clasp.']]),
   ('Common cutout problems', [[
     'Gaps between bracelet links fill with background: zoom in and use the Erase brush on each gap.',
     'A dark leather strap on a dark table merges with it: shoot on a light background instead.',
     'Reflections on the crystal are part of the photo, not the background. Fix them when you shoot, by moving the light.',
     'Shiny cases pick up the color of the room. Surround the watch with white card for clean, neutral reflections.']]),
   ('Settings that work', [
     'Square 1:1 with Product size around 80% keeps the whole strap in frame. White suits marketplaces; a dark gray or night gradient suits a luxury look on your own site and social posts.',
     'Make one cutout per strap or color option, all at the same angle and size, so shoppers can compare them.']),
   ('Marketplace notes', [[
     'Google Shopping bans added logos and text, so do not add a brand logo next to the watch. A logo printed on the dial is fine.',
     'Walmart wants the item cropped close, so raise Product size to about 90% for Walmart.']])],
  'faq': [('Why are watches photographed at 10:10?', 'The hands frame the brand logo and look symmetrical. It is a styling habit, not a marketplace rule.'),
          ('Can I remove glare from the watch glass?', 'Not with a background remover: the glare is on the product. Change the light angle when you shoot.')],
  'img': 'watch', 'platforms': ['google-shopping', 'walmart', 'ebay', 'facebook-instagram-shops']},

 {'slug': 'shoes', 'name': 'Shoes and sneakers', 'h1': 'Shoe photo background removal',
  'title': 'Shoe Photo Background Removal: Sneaker Photos on White',
  'desc': 'Clean shoe and sneaker photos: the angles buyers expect, how to keep laces and soles crisp in the cutout, and settings for white marketplace images.',
  'lead': 'Shoes are one of the easiest products to cut out and one of the most rewarding: a clean sneaker on white looks like a brand photo. These tips cover the angles, the laces and the soles.',
  'body': [
   ('The angles buyers look for', [[
     'Main image: one shoe in side view, toe pointing left, the outer side facing the camera.',
     'Then: a three-quarter front view, the pair from the top, the back of the heel and the sole.',
     'For used shoes: close-ups of the sole wear, the insole and any creases. Buyers check these first.']]),
   ('Keep the cutout crisp', [[
     'Stuff the shoe with paper so it holds its shape, and tuck in or neatly tie the laces.',
     'Shoot white sneakers on a gray or colored background. White on white makes the edge hard to find.',
     'Clean the sole edge before shooting: dirt on the rim looks like a bad cutout.',
     'If loose lace ends are cut off, paint them back with the Restore brush.']]),
   ('Settings that work', [
     'Square 1:1 suits most stores, but a single shoe is wide, so Landscape 16:9 or Original shape can show it bigger. Set Product size to about 85% and keep Soft shadow on so the shoe stands on the ground.',
     'Use one size and angle for every shoe in your store, so the grid looks even.']),
   ('Marketplace notes', [[
     'Walmart and TikTok Shop ask for a white main image; Walmart also wants a square, closely cropped image.',
     'eBay and Mercari need your own photos of used shoes. Show real wear in extra photos.']])],
  'faq': [('Which way should a shoe point in a product photo?', 'Most stores show a single shoe with the toe pointing left. Whatever you choose, use the same direction for every shoe.'),
          ('How do I photograph white sneakers?', 'On a light gray or colored background, so the edges stand out. Then switch the background to white in the editor.')],
  'img': 'shoe', 'platforms': ['walmart', 'ebay', 'tiktok-shop', 'mercari']},

 {'slug': 'clothing', 'name': 'Clothing', 'h1': 'Clothing photo background removal',
  'title': 'Clothing Photo Background Removal: Flat Lay and Hanger Shots',
  'desc': 'Clothing product photos without a model: flat lays and hanger shots, how to cut out fabric edges and hangers cleanly, and which background to use.',
  'lead': 'You do not need a model or a studio to sell clothes. A neat flat lay or hanger shot with a clean background works on most marketplaces. Here is how to get it right.',
  'body': [
   ('Flat lay or hanger?', [[
     'Flat lay: lay the item on a large plain sheet, smooth it, and shoot straight down from above. Best for T-shirts, kidswear, jeans and folded knits.',
     'Hanger: hang the item on a plain door or wall. Best for dresses, coats and shirts that need to show their length.',
     'Shoot from directly above or straight on. An angle makes the item look uneven.']]),
   ('Prepare the item', [[
     'Steam or iron it. A cutout shows every wrinkle.',
     'Fold sleeves into a natural shape, and button or zip the item as it would be worn.',
     'Remove lint and pet hair with tape before shooting.',
     'Use a matching hanger, or remove the hanger with the Erase brush after the cutout.']]),
   ('Fabric edges', [[
     'Fluffy knits and fur trims: shoot on a contrasting color so the fuzz stays attached to the item.',
     'Sheer fabrics: the background shows through, so shoot on white for a natural look and keep the background white.',
     'Black clothes: shoot on a light background and expose for the fabric, so its texture is visible.']]),
   ('Settings and notes', [
     'Portrait 4:5 suits most clothing; Square 1:1 suits marketplaces that crop square. Product size around 85%. Use the same background for every item.',
     ['Depop and TikTok Shop ask that children\'s swimwear and underwear be shown flat, with no child models.',
      'Some TikTok Shop fashion categories need at least one image with the item worn. Keep that one as a real photo.',
      'Poshmark recommends a clean, neutral background and a photo of the tag for new-with-tags items.']])],
  'faq': [('Can I sell clothes without a model?', 'Yes. Flat lays and hanger shots are accepted on most marketplaces. A few categories, such as some TikTok Shop fashion ones, ask for one worn image as well.'),
          ('How do I remove the hanger from a clothing photo?', 'After the cutout, use the Erase brush on the hanger hook. Keep a steady hand at the neckline.')],
  'img': 'tshirt', 'platforms': ['poshmark', 'depop', 'tiktok-shop', 'mercari']},

 {'slug': 'handbags', 'name': 'Handbags and bags', 'h1': 'Handbag photo background removal',
  'title': 'Handbag Photo Background Removal: Bags on White or Color',
  'desc': 'Clean handbag photos: stuff the bag, stand the handles, cut out straps and chains, and show leather texture. Settings for marketplaces and your own store.',
  'lead': 'A bag looks its best standing up, full and symmetrical, with the handles upright and the strap out of the way. Here is how to shoot and cut out handbags, backpacks and wallets.',
  'body': [
   ('Shape the bag first', [[
     'Fill it with paper or bubble wrap so it stands up and has no dents.',
     'Stand the handles up with a bit of tape behind them, out of sight.',
     'Tuck long shoulder straps behind the bag for the main image; show them in a second photo.',
     'Center the clasp or logo and shoot straight at the front.']]),
   ('Clean edges on straps and chains', [[
     'The gap between a handle and the bag must be cleared: zoom in and use the Erase brush if any background is left.',
     'Chain straps and thin buckles: shoot on a contrasting background and check them closely after the cutout.',
     'Patent leather reflects: surround the bag with white card to keep reflections neutral.']]),
   ('Settings that work', [
     'Square 1:1 with Product size around 85% and Soft shadow on, so the bag stands on a surface. For your own store, a warm beige or soft gray background flatters leather.',
     'Add extra photos: the inside, the base, the corners and the strap length next to a ruler.']),
   ('Marketplace notes', [[
     'Poshmark and Depop: use your own photos, and show labels and any wear.',
     'Walmart: a seamless white, closely cropped main image.']])],
  'faq': [('How do I make a handbag stand up for photos?', 'Fill it with paper and stand the handles up with tape hidden behind them.'),
          ('What background is best for leather bags?', 'White for marketplaces. A warm neutral color often shows leather texture better on your own site.')],
  'img': 'handbag', 'platforms': ['poshmark', 'depop', 'walmart', 'mercari']},

 {'slug': 'eyewear', 'name': 'Sunglasses and eyewear', 'h1': 'Sunglasses photo background removal',
  'title': 'Sunglasses Photo Background Removal: Clean Eyewear Photos',
  'desc': 'Photograph sunglasses and glasses for a clean cutout: open the arms, control lens reflections, keep tinted lenses see-through, and pick the right angle.',
  'lead': 'Sunglasses mix thin frames, curved lenses and reflections, so the shot matters as much as the cutout. Here is how to get clean eyewear photos.',
  'body': [
   ('The usual angles', [[
     'Front view with the arms open, lenses facing the camera: the main image.',
     'Three-quarter view showing one arm and the frame depth.',
     'Side view with the arm, then a close-up of the hinge and any logo.']]),
   ('Lenses and reflections', [[
     'Lenses mirror everything in front of them. Put white card in front of the glasses, with a hole for the camera.',
     'Tinted lenses show the background through them. Shoot on white so what shows through is clean.',
     'If the background shows inside the lenses after the cutout, decide on purpose: keep it for a see-through look, or use the Restore brush for solid lenses.']]),
   ('Thin frames', [[
     'Wire frames and thin arms need strong contrast. Shoot on a background that is clearly darker or lighter than the frame.',
     'Check the gap between the arms after the cutout and erase any background left there.',
     'Place the glasses on a small clear stand, or prop the arms on putty out of sight.']]),
   ('Settings that work', [
     'Landscape 16:9 or Square 1:1 with Product size around 85%. Sunglasses are wide, so a square leaves space above and below; that is fine for marketplaces that need squares.',
     'Turn Soft shadow on for folded glasses lying on a surface, and off for open frames shown floating.'])],
  'faq': [('Why do my sunglasses look gray after removing the background?', 'The lenses are tinted and show what was behind them. Shoot on white, or set a white background so the tint looks natural.'),
          ('Should eyewear be shown folded or open?', 'Open, facing the camera, for the main image. A folded shot is a good extra photo.')],
  'img': 'sunglasses', 'platforms': ['ebay', 'tiktok-shop', 'google-shopping', 'depop']},

 {'slug': 'glassware-and-bottles', 'name': 'Glass bottles and glassware', 'h1': 'Glass bottle photo background removal',
  'title': 'Glass Bottle Background Removal: Bottles, Jars and Glassware',
  'desc': 'Cut out glass bottles, jars and glassware cleanly: light glass from behind, keep labels sharp, handle see-through parts, and export on white.',
  'lead': 'Glass is see-through, so the background is part of what you see in the bottle. That makes glass the hardest material for any background remover. These steps give you the best chance of a clean result.',
  'body': [
   ('Light the glass, not the room', [[
     'Shoot on a plain white background, so what shows through the glass is white.',
     'Put the main light behind or to the side, not in front, so the edges glow instead of reflecting the camera.',
     'Add black card on both sides just out of frame. It draws clean dark lines along the glass edges, which also helps the cutout find them.',
     'Clean fingerprints and dust off the glass. They show far more on a clean background.']]),
   ('What to expect from the cutout', [[
     'Labels, caps and dark liquids cut out well.',
     'Clear, empty glass is hard: the cutout may make parts of it see-through. Check closely and use Restore on missing parts.',
     'Liquid inside a clear bottle shows the old background through it. Shooting on white avoids an odd color showing inside.']]),
   ('Settings that work', [
     'Pick white so the see-through parts match the new background, choose Square 1:1 or Portrait 4:5 for tall bottles, and set Product size to about 85%. Soft shadow helps a bottle look like it is standing on a surface.',
     'Avoid transparent PNG for clear glass on colored pages: a half-see-through bottle can look patchy. Export on the page\'s own color instead.']),
   ('Marketplace notes', [[
     'Walmart and TikTok Shop want a white main image; Google Shopping wants the product to fill 75 to 90%.',
     'Tall bottles leave empty space in a square. That is fine; do not stretch the bottle.']])],
  'faq': [('Can you remove the background from a clear glass bottle?', 'Yes, but clear glass is the hardest case. Shoot it on white with side light, then check the edges and fix them with the brushes.'),
          ('Why does my bottle look patchy on a colored background?', 'Clear glass shows what is behind it. On a new color the old background can show through. Shoot on white and keep the background white.')],
  'img': 'bottle', 'platforms': ['walmart', 'tiktok-shop', 'google-shopping', 'pinterest']},

 {'slug': 'cosmetics-and-makeup', 'name': 'Cosmetics and makeup', 'h1': 'Cosmetics photo background removal',
  'title': 'Cosmetics Photo Background Removal: Makeup and Skincare Products',
  'desc': 'Clean cosmetics photos: jars, tubes, palettes and lipsticks with sharp labels, true colors and a soft shadow. Settings for marketplaces and social posts.',
  'lead': 'Beauty shoppers judge color and finish from the photo. A clean cutout with true colors and a sharp label sells better than a busy bathroom shelf. Here is how to shoot and cut out cosmetics.',
  'body': [
   ('Shoot for true color', [[
     'Use daylight or a daylight bulb, and turn off warm room lights. Mixed light changes shade colors.',
     'Shoot palettes and powders from above, and jars and tubes from the front at label height.',
     'Open one product to show its texture or shade, next to the closed one in a second image.',
     'Wipe the packaging: powder marks and fingerprints show on a clean background.']]),
   ('Clean cutouts of small items', [[
     'Shiny caps reflect the room. Surround them with white card.',
     'Lipsticks and pencils are thin: leave space around them and check the tips after the cutout.',
     'Pumps and droppers have thin parts; use Restore if any part is lost.']]),
   ('Settings that work', [
     'White, Square 1:1 and Product size around 85% for marketplaces. For social posts, Portrait 4:5 on a peach or mint gradient looks fresh and matches beauty feeds.',
     'Use one background per product line so a whole range looks like a set.']),
   ('Marketplace notes', [[
     'Google Shopping does not allow promotional text such as "best seller" on the image.',
     'TikTok Shop does not allow added logos, text or promo stickers on product images.',
     'Show only what the buyer gets. Props such as flowers belong in extra lifestyle photos, not the main image.']])],
  'faq': [('How do I keep makeup colors accurate in photos?', 'Shoot in daylight, turn off warm lights, and do not use filters. The background removal does not change product colors.'),
          ('What background is best for skincare products?', 'White for marketplaces. Soft pastel colors or gradients suit social posts and your own store.')],
  'img': 'skincare', 'platforms': ['google-shopping', 'tiktok-shop', 'facebook-instagram-shops', 'pinterest']},

 {'slug': 'electronics', 'name': 'Electronics and gadgets', 'h1': 'Electronics photo background removal',
  'title': 'Electronics Photo Background Removal: Phones, Cameras, Gadgets',
  'desc': 'Clean electronics product photos: avoid screen glare, show ports and buttons, cut out cables neatly, and meet marketplace rules for the main image.',
  'lead': 'Electronics buyers zoom in on ports, buttons and condition. A clean cutout makes the item look new and lets the details stand out. Here is how to shoot gadgets, cameras and accessories.',
  'body': [
   ('Shoot the details buyers check', [[
     'Main image: the front, at a slight angle so you see the depth.',
     'Extra images: every side with its ports and buttons, the back, the included cables and the box.',
     'For used items: the serial label, screen condition and any scratches, as real photos.']]),
   ('Screens and glossy surfaces', [[
     'Turn screens off for a clean black glass, or show a plain screen. A busy screen distracts.',
     'Dust shows on black plastic. Wipe the item with a microfiber cloth right before the shot.',
     'Glossy cases mirror the room: shoot near a window with white card on the other side.']]),
   ('Cables and small parts', [[
     'Coil cables neatly and keep them away from the main device in the frame.',
     'Thin cables can lose bits in the cutout. Use the Restore brush, or shoot them on a contrasting color.',
     'Shoot accessories as their own cutouts. Marketplaces often do not allow collages as the main image.']]),
   ('Settings and notes', [
     'White, Square 1:1 and Product size about 85%; Landscape 16:9 for wide items such as keyboards and soundbars. Download JPG.',
     ['Newegg does not allow a person or body part in the main image, and its item feed takes JPG, JPEG or GIF, not PNG.',
      'eBay does not allow stock or catalog photos for used, damaged or defective items.',
      'Google Shopping does not allow condition labels such as "refurbished" written on the image.']])],
  'faq': [('Should the screen be on or off in product photos?', 'Off, or showing a plain image. Screens often glare, and marketplaces do not allow added text on the main image.'),
          ('Can I show a phone in a hand?', 'Not in the main image on Newegg. Elsewhere, keep the main image to the product alone and use hands in extra photos.')],
  'img': 'camera', 'platforms': ['newegg', 'ebay', 'google-shopping', 'walmart']},

 {'slug': 'furniture', 'name': 'Furniture', 'h1': 'Furniture photo background removal',
  'title': 'Furniture Photo Background Removal: Silo Images of Furniture',
  'desc': 'Make silo images of chairs, tables and sofas: shooting big items at home, clearing gaps between legs, adding a grounding shadow, and Wayfair sizes.',
  'lead': 'Big items are hard to shoot on a plain background, which is exactly where background removal helps. You can photograph a chair in your living room and turn it into a clean silo image.',
  'body': [
   ('Shooting big items at home', [[
     'Clear the space around the item and pull it away from the wall, so nothing touches it.',
     'Shoot from about the item\'s middle height, a few steps back, with the phone\'s normal lens (not wide-angle), so lines stay straight.',
     'Use daylight from a large window and turn off ceiling lights, which make uneven color.',
     'Take a front view and a three-quarter view. These two do most of the selling.']]),
   ('Clean cutouts of legs and frames', [[
     'The gaps between chair legs and under tables must be cleared: zoom in and use the Erase brush on any floor left there.',
     'Open-frame chairs, shelves and cane weave have many gaps. Check them all before downloading.',
     'Floor shadows under the item usually go with the background. Turn Soft shadow on to add a clean one back.']]),
   ('Settings that work', [
     'White, Square 1:1 and Product size around 85% for marketplaces. Soft shadow on, so heavy items do not look like they float.',
     'Make one silo for each fabric or finish, from the same spot and angle, so the color options line up.']),
   ('Marketplace notes', [[
     'Wayfair asks for at least 1000 x 1000 px to be featured, recommends 2000 x 2000, and wants silo images plus room shots.',
     'Walmart allows large items in an expected setting, but a white cutout is the safest main image.']])],
  'faq': [('What is a silo image of furniture?', 'A photo of the furniture alone on a plain background, usually white, with no room around it.'),
          ('How do I photograph furniture without a studio?', 'Clear space around it, shoot in daylight from mid-height, then remove the background and add a soft shadow.')],
  'img': 'lamp', 'platforms': ['wayfair', 'walmart', 'facebook-instagram-shops', 'ebay']},

 {'slug': 'candles', 'name': 'Candles', 'h1': 'Candle photo background removal',
  'title': 'Candle Photo Background Removal: Jars, Pillars and Labels',
  'desc': 'Candle product photos: jar and pillar candles with sharp labels, lit or unlit, wax color that looks true, and clean cutouts of wicks and lids.',
  'lead': 'Candles sell on mood, but the main image still needs to show the product clearly: the jar, the label and the wax color. Here is how to get a clean main image and keep the cozy shots for later.',
  'body': [
   ('Lit or unlit?', [[
     'Main image: unlit, so the label, wax color and wick are clear. A flame can blur and changes the colors around it.',
     'Extra images: a lit shot in a warm room, which you keep as a real photo with its background.',
     'If you sell several scents, keep the same angle and lid position for all of them.']]),
   ('Shoot for a clean cutout', [[
     'Turn the jar so the label faces the camera straight on.',
     'Glass jars reflect: put white card around them and use window light from one side.',
     'Thin wicks can be lost in the cutout. Use the Restore brush with a small size if the wick disappears.',
     'Place lids leaning against the jar or beside it, not on top, to show both.']]),
   ('Settings that work', [
     'White or a soft cream background, Square 1:1, Product size around 80% and Soft shadow on. Cream backgrounds suit candles on your own store and on Etsy.',
     'For social posts, Portrait 4:5 on a warm gradient works well.']),
   ('Marketplace notes', [[
     'Etsy shows transparent PNGs on black, so always download candle images with a background for Etsy. Etsy also asks for one unedited photo of most items, so keep one original photo in the listing.',
     'Pinterest adds a faint tint over pure white, so a cream or soft color background often looks better there.']])],
  'faq': [('Should candle product photos be lit?', 'Not the main image: unlit shows the label and wax color clearly. Add lit photos as extra images.'),
          ('What background suits candles?', 'White for big marketplaces; cream or warm neutral for Etsy, Pinterest and your own store.')],
  'img': None, 'platforms': ['etsy', 'pinterest', 'shopify', 'facebook-instagram-shops']},

 {'slug': 'kitchenware', 'name': 'Kitchenware', 'h1': 'Kitchenware photo background removal',
  'title': 'Kitchenware Photo Background Removal: Pots, Pans, Utensils',
  'desc': 'Clean photos of pots, pans, knives and utensils: tame reflections on steel, show handles and lids, and make matching cutouts for sets.',
  'lead': 'Stainless steel and glossy pans reflect everything in your kitchen. A clean cutout helps, but the shot has to control reflections first. Here is how to photograph cookware and utensils.',
  'body': [
   ('Control reflections on metal', [[
     'Shoot near a window, then put white card or a white sheet on the other side and in front of the item.',
     'Steel looks best with smooth gradients, not sharp spots. Diffuse the window with a thin curtain.',
     'Clean fingerprints and water marks; they show strongly on polished steel.',
     'Black nonstick pans: aim the light at an angle so the surface shows texture instead of a flat black hole.']]),
   ('Angles that sell cookware', [[
     'Pans: a three-quarter view from above so you see inside the pan and the handle.',
     'Pots: the lid on, at eye level, plus a top view with the lid off.',
     'Knives and utensils: lay them flat and shoot from directly above.',
     'Sets: shoot each piece alone and the full set together.']]),
   ('Settings that work', [
     'White, Square 1:1 and Product size around 85%. For long items such as knives, use Landscape 16:9. Soft shadow on for pans and pots; off for flat-laid utensils.',
     'Do the whole set in one batch with the same settings, so every piece matches.']),
   ('Marketplace notes', [[
     'Google Shopping and Walmart do not allow props or items that are not sold with the product in the main image. Keep the food and table setting for extra images.',
     'Walmart recommends at least 4 images: use them for the lid, the handle, the base and the set.']])],
  'faq': [('How do I stop reflections in stainless steel photos?', 'Surround the item with white card and use soft window light. The background remover cannot remove reflections on the metal itself.'),
          ('Can I show food in the pan?', 'Not in the main image on most marketplaces, if the food is not sold with it. Use it in an extra photo.')],
  'img': 'mug', 'platforms': ['walmart', 'google-shopping', 'ebay', 'woocommerce']},

 {'slug': 'packaged-food', 'name': 'Packaged food', 'h1': 'Packaged food photo background removal',
  'title': 'Packaged Food Photo Background Removal: Snacks, Jars, Sauces',
  'desc': 'Product photos for packaged food: sharp, readable labels, front-facing packs, glossy wrappers without glare, and marketplace rules such as showing the packaging.',
  'lead': 'For packaged food, the label is the product: buyers read the name, the flavor and the weight from the photo. Here is how to shoot snacks, jars, spices and sauces so the label is sharp and the cutout is clean.',
  'body': [
   ('Make the label readable', [[
     'Shoot the pack straight on, at label height, so text is not slanted.',
     'Smooth out bags and pouches. Fill soft packs a little so they stand up.',
     'Glossy wrappers glare: tilt the pack slightly away from the window until the glare moves off the text.',
     'Use a sharp, full-size photo. Small text blurs first.']]),
   ('Jars, bottles and sauces', [[
     'Turn the jar so the label is centered, and wipe drips off the rim.',
     'Clear jars show the background through the food at the edges. Shoot on white so the edges look clean.',
     'Line up a range of flavors at the same angle for a matching set of images.']]),
   ('Settings that work', [
     'White, Square 1:1, Product size around 85%, Soft shadow on. Download JPG so files stay small.',
     'For social posts, put the pack on a color that matches the flavor, such as a soft red for a tomato sauce.']),
   ('Marketplace notes', [[
     'TikTok Shop says food listings must show the packaging, so the packed product must be in the images.',
     'Google Shopping and Walmart do not allow promotional text on the image, so keep "new" or "sale" badges off.',
     'Show only what the buyer gets. Serving suggestions belong in extra images, and should match what is in the pack.']])],
  'faq': [('Do I need to show the packaging in food product photos?', 'On TikTok Shop, yes: food listings must show the packaging. It is a good idea everywhere, because buyers read the label.'),
          ('How do I stop glare on chip bags and wrappers?', 'Tilt the pack slightly away from the light until the bright spot moves off the label, and use soft window light.')],
  'img': None, 'platforms': ['tiktok-shop', 'walmart', 'google-shopping', 'facebook-instagram-shops']},

 {'slug': 'car-parts', 'name': 'Car parts and accessories', 'h1': 'Car parts photo background removal',
  'title': 'Car Parts Photo Background Removal: Clean Auto Parts Photos',
  'desc': 'Photograph car parts and accessories for listings: show part numbers and connectors, clean greasy edges, and cut out odd shapes on white.',
  'lead': 'Buyers of car parts need to see that the part fits: its shape, its connectors and its part number. A clean background makes all of that easier to see than a garage floor.',
  'body': [
   ('Show what proves the fit', [[
     'Main image: the whole part on its own, from the angle it is usually pictured in catalogs.',
     'Extra images: the part number or label, every connector or mounting point, and a ruler for size.',
     'For used parts: real photos of wear, cracks and corrosion. Buyers and marketplaces expect them.']]),
   ('Clean cutouts of odd shapes', [[
     'Wipe grease and dust off before shooting. Dirt on the edge can be read as background.',
     'Lay flat parts on a plain sheet and shoot from above; stand round parts on a small block hidden behind them.',
     'Brackets and frames have holes: check each one after the cutout and erase any background left inside.',
     'Wires and hoses: shoot on a contrasting color and use Restore on any thin parts that are lost.']]),
   ('Settings that work', [
     'White, Square 1:1 or Landscape 16:9 for long parts, Product size around 85%, Soft shadow off for a catalog look. Download JPG.',
     'Shoot every part in the same spot with the same light, so a whole parts catalog looks consistent.']),
   ('Marketplace notes', [[
     'eBay does not allow stock or catalog photos for used, damaged or defective items.',
     'Google Shopping allows generic images for its Vehicles and Parts category, but a photo of the real part is still clearer for buyers.',
     'Google and eBay do not allow added text or watermarks, so do not write the part number on the image; show the label on the part.']])],
  'faq': [('What photos do car part buyers want?', 'The whole part, the part number, every connector and mounting point, and any wear on used parts.'),
          ('Can I use the manufacturer\'s photo for a used part on eBay?', 'No. eBay does not allow stock or catalog photos for used, damaged or defective items.')],
  'img': None, 'platforms': ['ebay', 'google-shopping', 'walmart', 'mercari']},

 {'slug': 'books', 'name': 'Books', 'h1': 'Book photo background removal',
  'title': 'Book Photo Background Removal: Clean Photos of Books to Sell',
  'desc': 'Photograph books for resale and stores: flat covers without glare, the spine and condition, and clean cutouts on white that look like catalog images.',
  'lead': 'For new books, the cover is the product photo. For used books, buyers want to see the real condition. Here is how to photograph both and cut them out cleanly.',
  'body': [
   ('Covers without glare', [[
     'Lay the book flat and shoot from directly above, with the phone parallel to the cover, so the edges stay straight.',
     'Glossy covers and plastic jackets glare: use window light from the side, never the phone flash.',
     'Fill the frame with the book, leaving a small margin, so the title is sharp.',
     'For a 3D look, stand the book and shoot it at a slight angle to show the spine.']]),
   ('Show the condition of used books', [[
     'Extra photos of the spine, the corners, the page edges and the copyright page.',
     'Show any marks, writing or damage clearly. On eBay, used items need your own photos.',
     'For signed or rare books, add a close-up of the signature or the first-edition details.']]),
   ('Settings that work', [
     'White, Original shape or Portrait 4:5 (most covers are taller than they are wide), Product size around 85%, Soft shadow on for a standing book. Square 1:1 if your marketplace crops square.',
     'If a book has a white cover, shoot it on a gray background so its edges stand out, then switch to white.']),
   ('Marketplace notes', [[
     'eBay and Mercari want your own photos of used items, not copies from online stores.',
     'Depop removes listings that use stock images.']])],
  'faq': [('How do I photograph a white book cover on white?', 'Shoot it on gray, so the edge is clear, then set a white background. Soft shadow helps it stand out.'),
          ('Can I use the publisher\'s cover image to sell a used book?', 'On eBay, Mercari and Depop, use your own photos of the actual copy for used items.')],
  'img': None, 'platforms': ['ebay', 'mercari', 'depop', 'woocommerce']},
]
