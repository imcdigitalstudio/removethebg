"""Extra, page-specific content for the use-case pages (added Dec 2026 for SEO: each page needs its own useful detail,
not only the shared template). build.py adds it under the Tips section.
desc: meta description (about 140-155 characters). more: sections in the same format as guides.py bodies.
faq_add: extra questions for this page. tip_fix / step_fix: replace a tip or step by its position (0-based).
Marketplace rules change: CHECKED is shown on the page, so update it when you check the rules again."""

CHECKED = '29 December 2026'

MORE = {
 'amazon-product-photo-background-remover': {
  'desc': 'Make Amazon main images on pure white (RGB 255, 255, 255) with the product filling 85% of the frame, at 1,000 px or more for zoom. Pay per photo.',
  'more': [
   ("What Amazon asks for in a main image", [[
     'Background: pure white, RGB 255, 255, 255 (#FFFFFF). Light grey from a home photo setup is not pure white.',
     'Product size: the product should fill about 85% of the frame.',
     'Pixels: at least 1,000 px on the longest side, so shoppers can zoom. Amazon allows up to 10,000 px.',
     'File type: JPEG is preferred. PNG, TIFF and non-animated GIF are also accepted.',
     'Nothing extra: no text, logos, badges, watermarks or props that are not part of what you sell.'],
     f'These rules are from Amazon Seller Central, as we read them on {CHECKED}. Some categories, such as clothing, have extra rules, and Amazon can change them. Check Seller Central before you upload many listings.']),
   ("Why main images get rejected", [[
     'The background is off-white or grey instead of pure white.',
     'The product is too small in the frame, or it is cut off at the edges.',
     'There is text, a logo or a "Best seller" style badge on the photo.',
     'Extra items appear that the buyer does not get.']]),
   ("Settings that match", [
     'In the editor, pick the white swatch, choose Square 1:1, set Product size to 85% and download JPG. Downloads go up to 4000 px, well above the 1,000 px needed for zoom. Use the same settings for every product so your search results look even.'])],
  'faq_add': [('Is the white really RGB 255, 255, 255?', 'Yes. The white swatch fills the background with exactly #FFFFFF, which is RGB 255, 255, 255.')],
 },
 'etsy-listing-image-editor': {
  'desc': 'Clean Etsy listing photos: at least 2,000 px, landscape or square, with a colour background. Transparent PNGs show black on Etsy, so export JPG.',
  'more': [
   ("What Etsy asks for", [[
     'Size: at least 2,000 px wide and high is recommended. The first photo must be at least 635 px.',
     'Shape: make the first photo landscape or square, and keep the other photos the same shape.',
     'Framing: keep the product in the centre with space around it. Etsy crops thumbnails to square, portrait and landscape in different places.',
     'Transparency: Etsy does not support transparent PNGs. Transparent areas show as black, so always add a background.',
     'File size: files over 1 MB can fail to upload on a slow connection. JPG files are smaller.'],
     f'These points are from the Etsy Help Center, as we read it on {CHECKED}. Etsy can change them.']),
   ("Keep one unedited photo", [
     "Etsy's image rules ask for at least one photo of the actual item that is not edited at all, against a real background, for most kinds of items. A light box or a white backdrop counts. Your other photos can be cropped, color-adjusted or have the background changed, as long as the edits do not hide damage or change how the item looks. Etsy also suggests saying in the listing if you used AI to edit photos.",
     "So for Etsy: keep one original photo in the listing, and use background-removed photos for the others. Print-on-demand items, digital downloads and craft patterns are among the exceptions. Read Etsy's article on listing image requirements for the full list."]),
   ("Handmade looks best on soft colour", [
     'Etsy buyers want to see the real item and its texture. Use a soft, warm colour or a light gradient instead of stark white for the first photo, and keep at least one natural photo of the item in use. Use the same background colour across your shop so your listings look like one brand.'])],
  'faq_add': [("Can every Etsy photo have its background removed?", "No. For most items Etsy asks for at least one unedited photo of the actual item against a real background. Edit the other photos, and keep that one as it is."), ('Why does my photo look black on Etsy?', 'Etsy shows transparent areas as black. Pick a background colour in the editor before you download, or download JPG.')],
  'faq_fix': {1: ('Which size works for Etsy?', 'Etsy recommends at least 2,000 px wide and high, with a landscape or square first photo. Downloads here go up to 4000 px.')},
  'step_fix': {2: ('Export', 'Download JPG, or PNG with a colour background. Etsy shows transparent areas as black.')},
 },
 'shopify-product-image-editor': {
  'desc': 'Give your Shopify store one look: the same background, square size and product framing on every image, in batches of up to 100 photos.',
  'more': [
   ("Why one shape matters on Shopify", [
     'Most Shopify themes show products in a grid. If some photos are square and some are tall, the grid looks uneven or the theme crops your products. Make every product image the same shape, usually Square 1:1, with the same product size.']),
   ("Small things that help your Shopify SEO", [[
     'Name files after the product before you upload, for example blue-ceramic-mug.jpg, not IMG_2041.jpg.',
     'Add alt text to each image in Shopify admin. Describe the product in plain words.',
     'Use JPG for photos on white or colour. Smaller files make your store load faster.',
     'Keep one main photo style for every product, and use the extra slots for detail and in-use photos.']])],
 },
 'product-photo-background-remover': {
  'desc': 'Remove the background from product photos in seconds: sharp edges, no halo, at your photo\'s own resolution. Download up to 4000 px with no watermark.',
  'more': [
   ("Which products cut out best", [[
     'Easy: shoes, bags, boxes, bottles with labels, toys, tools and electronics with clear edges.',
     'Harder: clear glass, thin chains and jewellery, fur and fluffy fabric, and white products on a white wall.',
     'Fix: shoot hard products on a background with strong contrast, then use the Erase and Restore brushes for small spots.']]),
   ("Before you take the photo", [[
     'Use soft daylight from a window, not direct sun.',
     'Put the product on a plain surface with space around it.',
     'Keep the whole product in the frame. The cutout cannot bring back parts that are not in the photo.',
     'Take the photo at full resolution. A bigger photo gives a sharper cutout.']])],
 },
 'white-background-product-photos': {
  'desc': 'Put products on pure white #FFFFFF with even framing and an optional soft shadow, ready for Amazon, eBay, Walmart and catalogs. Pay per photo.',
  'more': [
   ("Pure white or near white?", [
     'A photo taken on white paper or a white wall is almost never pure white. The camera sees light grey (about 240 to 250 instead of 255). Marketplaces that ask for white, like Amazon, mean pure white: RGB 255, 255, 255. The editor replaces the whole background with exact #FFFFFF, so there is no grey left at the edges.']),
   ("Shadow or no shadow?", [[
     'Soft shadow on: the product looks like it stands on a surface. Good for your own store and catalogs.',
     'Soft shadow off: a clean cutout on white. Choose this if a marketplace asks for no shadows, or to match listings you already have.',
     'Whichever you pick, use it for every product in the same catalog.']])],
 },
 'transparent-png-maker': {
  'desc': 'Make a transparent PNG from any photo for mockups, slides, Canva designs and ads. Check edges on dark and light, and download up to 4000 px.',
  'more': [
   ("Where a transparent PNG is useful", [[
     'Designs in Canva, Photoshop or Figma, where you place the product on your own background.',
     'Mockups, slides, banners and ads.',
     'Stickers and print, where only the product should show.']]),
   ("Where it is not the right choice", [
     'Many marketplaces want a JPG on a background, not transparency. Etsy, for example, shows transparent areas as black, and Amazon main images need pure white. For listings, pick a background in the editor and download JPG instead. See the guide on PNG or JPG for more.'])],
 },
 'ecommerce-background-remover': {
  'desc': 'One tool for your store, marketplaces and social: white for listings, 4:5 for posts, 9:16 for stories, all from one cutout. Pay per photo, no subscription.',
  'more': [
   ("One cutout, every channel", [[
     'Marketplace main image: pure white, Square 1:1, product at about 85%, JPG.',
     'Your own store: white or a light brand colour, Square 1:1, the same product size on every page.',
     'Instagram and Facebook posts: Portrait 4:5 on a brand colour.',
     'Stories, reels covers and WhatsApp status: Story 9:16.',
     'Website banners: Landscape 16:9.']]),
   ("Make a simple photo style guide", [
     'Write down your background colour, shape and product size once, and use them for every new product. A catalog where every photo matches looks more trustworthy and makes products easier to compare. Changing colour, size and shape after the cutout costs no extra credit.'])],
 },
 'product-photo-background-changer': {
  'desc': 'Change a product photo\'s background to white, a brand colour or a soft gradient, with a soft shadow so it looks photographed, not pasted.',
  'more': [
   ("Choosing a background colour", [[
     'Contrast: a light product looks best on a mid or dark colour, and a dark product on a light one.',
     'Brand: use one of your brand colours for social posts and banners.',
     'Calm: soft, light colours and gentle gradients keep the attention on the product.',
     'Listings: most marketplaces still want white for the main image.']]),
   ("Make it look real", [
     'Keep the soft shadow on so the product looks like it stands on a surface. Pick a background that suits the product: warm tones for food, wood and handmade items, cool tones for tech and cosmetics. Use the custom colour picker to match a colour exactly.'])],
 },
 'bulk-background-remover': {
  'desc': 'Remove backgrounds from up to 100 product photos at once with one setting, check each one, and download them all as a single ZIP file.',
  'more': [
   ("A simple workflow for a big catalog", [[
     'Sort your photos into groups of similar products, such as all mugs or all shoes.',
     'Rename the files after the products before you add them. Downloads keep the names.',
     'Add one group (up to 100 photos) and pick one background, shape and product size.',
     'Click through the thumbnails and fix any small spots with the brushes.',
     'Download all as one ZIP, then start the next group with the same settings.']]),
   ("What a big batch costs", [
     'Each photo uses 1 credit, whether you add one photo or a hundred. The 1,000-photo pack works out to ₹5 a photo and stays valid for 12 months, so a whole catalog can be done in one go or over several weeks.'])],
 },
 'background-remover-for-agencies': {
  'desc': 'Background removal for agencies: batches of 100 client photos, the client\'s brand colour, PNG and JPG delivery, and photos that are never stored.',
  'more': [
   ("Deliver what the client needs", [[
     'Transparent PNGs for their designers, so they can place products anywhere.',
     'White JPGs for marketplace listings.',
     'Brand-colour JPGs in 4:5 and 9:16 for social.',
     'One ZIP per client or per product range, with file names kept.']]),
   ("Client photos stay private", [
     'Photos are sent over an encrypted connection, processed and sent straight back. They are not stored, and nothing is shared. That matters for products that are not launched yet.'])],
 },
 'perfume-product-photo-editor': {
  'desc': 'Product photos for perfume, skincare and beauty: clean cutouts of bottles, jars and tubes on white or colour, with tips for glass and reflections.',
  'more': [
   ("Glass bottles and reflections", [[
     'Clear glass shows what is behind it. Shoot perfume bottles against a plain background so no room or window shows through.',
     'Put a black card at each side of the bottle, out of the frame, to give the glass dark, clean edges.',
     'Keep windows and lamps out of the reflections on the bottle.',
     'After the cutout, zoom in on the cap and the edges of the glass and fix small spots with Erase and Restore.']]),
   ("Jars, tubes and labels", [
     'Turn the label straight to the camera and make sure the text is sharp. Shoot matching products in a range at the same angle and size, then use the same background colour for all of them so the range looks like a set. Soft pink, peach and mint backgrounds suit skincare; deep colours suit fragrance.'])],
 },
 'profile-picture-background-remover': {
  'desc': 'Remove the background from a profile photo and put it on a clean colour or gradient, in a square size for LinkedIn, WhatsApp and other profiles.',
  'more': [
   ("Choosing a background", [[
     'Work profiles: a calm, plain colour such as light grey or soft blue.',
     'Shop and brand profiles: one of your brand colours, the same on every platform.',
     'Contrast: pick a colour that is different from your clothes so the edges stay clear.']]),
   ("Size for profiles", [
     'Most profile pictures are shown as a circle cut from a square. Choose Square 1:1 and leave a little space around the head and shoulders so nothing important is cut off by the circle.'])],
 },
}
