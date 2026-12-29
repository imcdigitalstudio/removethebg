"""Size, background and format pages (/tools/<slug>/) and honest comparison pages (/compare/<slug>/). Added Dec 2026.
Editor facts used here (from assets/js/app.js): shapes Original, Square 1:1, Portrait 4:5, Story 9:16, Landscape 16:9;
Product size 50-98%; backgrounds transparent, white, 4 gradients (sky, peach, mint, night) and any custom color;
Soft shadow (not on transparent); PNG or JPG (JPG is flattened on white); a single download with a shape chosen is up to
1.5x the photo's longest side, capped at 4000 px; ZIP downloads keep the photo's longest side.
Competitor facts were read on their own pages on 29 December 2026 (see COMPARED)."""

T = '2026-12-29'
SIZE_NOTE = ('The editor does not ask for an exact pixel size. When you pick a shape, a single download is up to 1.5 times your photo\'s longest side, '
             'up to 4000 px. ZIP downloads keep your photo\'s longest side. For an exact size, start from a big enough photo, then resize the file in any image app.')

TOOLS = [
 {'slug': 'square-product-photo-maker', 'name': 'Square product photos (1:1)', 'img': 'skincare',
  'title': 'Square Product Photo Maker: 1:1 Images for Every Marketplace',
  'desc': 'Turn any product photo into a square 1:1 image with the product centered and filling the frame. The shape Walmart, TikTok Shop and most stores use.',
  'lead': 'Square is the safest shape for product photos: Walmart asks for 1:1, TikTok Shop for square images, and most store themes crop thumbnails square. Here is how to make one that keeps the whole product in view.',
  'body': [
   ('Who uses square', [['Walmart: 1:1, 2200 x 2200 px main images.', 'TikTok Shop: square images of at least 600 x 600 px.', 'eBay: 1:1 or 16:9 look best.', 'WooCommerce: shop thumbnails are cropped square by default.', 'Wix: square recommended on mobile.']]),
   ('Make one in the editor', [['Add your photo and wait for the background to be removed.', 'Choose Square 1:1 under Size.', 'Set Product size: about 85% for most marketplaces, 80 to 85% for Google Shopping, 90 to 95% for Walmart.', 'Pick a background and turn Soft shadow on or off.', 'Download as JPG for marketplaces, or PNG for a transparent square.']]),
   ('Tall and wide products', ['A bottle or a lamp is taller than it is wide, so a square leaves space on both sides. That is normal: the editor scales the product by its longest side, so it never gets cut off. Do not stretch the product to fill the square.']),
   ('Why not crop the original photo?', ['Cropping a photo to a square often cuts off part of the product or leaves it off-center. Removing the background first lets the editor place the product exactly in the middle at the size you set.']),
   ('Size', [SIZE_NOTE])],
  'faq': [('What size should a square product photo be?', 'It depends on where you sell: 2200 x 2200 px for Walmart, at least 600 x 600 for TikTok Shop, about 1600 x 1600 recommended on eBay.'),
          ('Does the product get cut off in a square?', 'No. The editor scales the product by its longest side to the Product size you choose, so it always fits.')],
  'links': ['image-requirements/walmart', 'image-requirements/tiktok-shop', 'guides/how-much-should-product-fill-frame']},

 {'slug': 'portrait-4x5-product-image', 'name': 'Portrait product images (4:5)', 'img': 'bottle',
  'title': 'Portrait 4:5 Product Images for Instagram and Fashion Stores',
  'desc': 'Make portrait 4:5 product images for Instagram posts, fashion stores and Pinterest: product centered, clean background, tall products shown bigger.',
  'lead': 'Portrait 4:5 is taller than a square, so tall products look bigger in it and it takes more room in a phone feed. It suits Instagram posts, clothing stores and Pinterest.',
  'body': [
   ('Where 4:5 works', [['Instagram feed posts and product ads, where 4:5 fills more of the screen than a square.', 'Fashion and clothing stores that show long items such as dresses and coats.', 'Bottles, vases and lamps, which look small in a square.', 'Pinterest: 4:5 is shorter than the 2:3 Pinterest recommends for ads, so it is never cut off in feeds.']]),
   ('Make one', [['Remove the background from your photo.', 'Choose Portrait 4:5 under Size.', 'Set Product size to about 85%. For tall products, the height sets the size.', 'Pick white for a store, or a gradient or brand color for social posts.', 'Download as JPG.']]),
   ('Where not to use it', ['Marketplace main images that must be square, such as Walmart and TikTok Shop. Make a square for those from the same cutout; changing the shape costs no extra credit.']),
   ('Size', [SIZE_NOTE])],
  'faq': [('What pixel size is 4:5?', 'Any size with that shape, such as 1080 x 1350 or 1600 x 2000. The editor exports in 4:5 at up to 4000 px tall.'),
          ('Is 4:5 good for Pinterest?', 'Pinterest recommends 2:3 for ads. A 4:5 image is a bit shorter, so it is never cut off, but it takes less space than a full 2:3 Pin.')],
  'links': ['guides/instagram-product-post-sizes', 'image-requirements/pinterest', 'product-photos/clothing']},

 {'slug': 'story-9x16-product-image', 'name': 'Story product images (9:16)', 'img': 'sunglasses',
  'title': 'Story Size Product Images (9:16) for Instagram and WhatsApp',
  'desc': 'Make 9:16 product images for Instagram Stories, WhatsApp Status and full-screen phone views: product centered, space for text, clean background.',
  'lead': 'Stories and status updates fill the whole phone screen in a tall 9:16 shape. A product cutout on a clean color, with space above and below, makes a story that looks designed in seconds.',
  'body': [
   ('Where 9:16 is used', [['Instagram and Facebook Stories.', 'WhatsApp Status.', 'Full-screen phone wallpapers and vertical video covers.']]),
   ('Make one', [['Remove the background from your photo.', 'Choose Story 9:16 under Size.', 'Set Product size to about 60 to 70%, so there is room above for a title and below for a price or link sticker added in the app.', 'Pick a gradient (sky, peach, mint or night) or your brand color. Pure white looks plain in stories.', 'Download as JPG and post it from your phone.']]),
   ('Keep the edges clear', ['Story apps put your name at the top and reply buttons at the bottom. Keep the product in the middle and leave about the top and bottom tenth of the image clear of anything important.']),
   ('Size', [SIZE_NOTE])],
  'faq': [('What size is a story image?', 'Stories use a 9:16 shape, commonly 1080 x 1920 pixels.'),
          ('Can I add text in the editor?', 'No. The editor makes the cutout, background and size. Add text and stickers in your story app or design tool.')],
  'links': ['guides/instagram-product-post-sizes', 'tools/gradient-background-product-photo', 'image-requirements/facebook-instagram-shops']},

 {'slug': 'landscape-16x9-product-banner', 'name': 'Landscape product banners (16:9)', 'img': 'camera',
  'title': 'Landscape 16:9 Product Images and Banners from Any Photo',
  'desc': 'Make wide 16:9 product images for website banners, wide products such as shoes and keyboards, eBay listings and slides, with the product centered.',
  'lead': 'Wide 16:9 images suit website banners, slides and wide products like shoes, keyboards and soundbars, which look tiny in a square.',
  'body': [
   ('Where 16:9 works', [['Website hero banners and category headers.', 'Wide products, which fill more of a 16:9 frame than a square.', 'eBay, which says 1:1 or 16:9 look best.', 'Slides, YouTube thumbnails and email headers.']]),
   ('Make one', [['Remove the background from your photo.', 'Choose Landscape 16:9 under Size.', 'For a wide product, set Product size to about 85%. For a banner with text beside the product, set it lower, around 55 to 65%.', 'Pick a background that matches your site.', 'Download as JPG, or PNG with a transparent background to place it in your own banner design.']]),
   ('Product on one side', ['The editor centers the product. For a banner with the product on one side and text on the other, download a transparent PNG and place it in your design tool.']),
   ('Size', [SIZE_NOTE])],
  'faq': [('What pixel size is 16:9?', 'Common sizes are 1920 x 1080 and 1280 x 720. The editor exports 16:9 at up to 4000 px wide.'),
          ('Can marketplaces use 16:9 images?', 'Some, like eBay, accept them. Marketplaces that ask for square main images, such as Walmart, need a 1:1 image.')],
  'links': ['image-requirements/ebay', 'product-photos/shoes', 'product-photos/electronics']},

 {'slug': '1000x1000-product-image', 'name': '1000 x 1000 product images', 'img': None,
  'title': '1000 x 1000 Product Images: Who Needs Them and How to Make Them',
  'desc': '1000 x 1000 px product images: where 1,000 px is the minimum (Amazon zoom, Wayfair), where it is too small, and how to make a clean square at this size.',
  'lead': '1000 pixels is a common threshold: Amazon needs at least 1,000 px on the longest side for zoom, and Wayfair asks for 1000 x 1000 px to feature a product. For most other places it is a floor, not a target.',
  'body': [
   ('Where 1,000 px matters', [['Amazon: at least 1,000 px on the longest side for zoom.', 'Wayfair: at least 1000 x 1000 px to be featured; 2000 x 2000 recommended.', 'Pinterest catalogs: the main image should be at least 1000 x 1500 px.']]),
   ('Where it is not enough', [['Walmart lists 2200 x 2200 px and needs 1500 x 1500 for zoom.', 'Squarespace says images under 1500 px wide may look blurry.', 'Wix\'s help page lists 3000 x 3000 px as a minimum.']]),
   ('Make one', [['Start from a photo of at least about 700 px on its longest side (any phone photo is far bigger).', 'Remove the background and choose Square 1:1 with Product size about 85%.', 'Download. If you need exactly 1000 x 1000, resize the file in any image app; going down in size keeps it sharp.']]),
   ('Bigger is usually better', ['Unless a platform sets a maximum or your store needs small files, export larger than 1000 px. Shoppers zoom, and screens keep getting sharper.']),
   ('Size', [SIZE_NOTE])],
  'faq': [('Is 1000 x 1000 enough for Amazon?', 'It meets the 1,000 px minimum for zoom. Larger images, up to 10,000 px, give a better zoom.'),
          ('How do I make an image exactly 1000 x 1000?', 'Make a square cutout, then resize it to 1000 x 1000 in any image app, such as your phone\'s photo editor.')],
  'links': ['amazon-product-photo-background-remover', 'image-requirements/wayfair', 'guides/product-image-size-for-zoom']},

 {'slug': '1500x1500-product-image', 'name': '1500 x 1500 product images', 'img': None,
  'title': '1500 x 1500 Product Images for Zoom on Walmart and Google',
  'desc': '1500 x 1500 px product images: the zoom size for Walmart and the size Google Shopping recommends. How to make a sharp square at 1500 px or more.',
  'lead': '1500 x 1500 pixels is where zoom starts on Walmart, and about 1500 x 1500 is what Google Merchant Center recommends. It is a good middle size for most marketplaces.',
  'body': [
   ('Who asks for it', [['Walmart: images need at least 1500 x 1500 px for zoom (2200 x 2200 is the listed size).', 'Google Shopping: about 1500 x 1500 px or more recommended.', 'Squarespace: images under 1500 px wide may look blurry.']]),
   ('Make one', [['Use a photo of at least about 1000 px on its longest side.', 'Remove the background, choose Square 1:1 and set Product size.', 'Download as JPG. A single download is up to 1.5 times your photo\'s longest side, so a 1000 px photo gives about 1500 px.', 'Check the pixel size in your file viewer before uploading.']]),
   ('Common problems', [['Photos sent through chat apps are often shrunk below 1500 px. Use the original from your phone.', 'Cropping a small product out of a big photo leaves fewer pixels. Get closer when you shoot.']]),
   ('Size', [SIZE_NOTE])],
  'faq': [('Is 1500 x 1500 enough for Walmart?', 'It meets Walmart\'s zoom minimum. Walmart lists 2200 x 2200 px as its image size.'),
          ('What file type should a 1500 px product image be?', 'JPG on white for marketplaces. It stays small, usually well under 1 MB.')],
  'links': ['image-requirements/walmart', 'image-requirements/google-shopping', 'guides/product-image-size-for-zoom']},

 {'slug': '2000x2000-product-image', 'name': '2000 x 2000 product images', 'img': None,
  'title': '2000 x 2000 Product Images for Wayfair, Etsy and Your Store',
  'desc': '2000 x 2000 px product images: recommended by Wayfair, close to Etsy\'s 2,000 px advice, sharp for zoom on any store. How to make them from a phone photo.',
  'lead': '2000 x 2000 pixels is a safe, sharp size for almost every marketplace and store: Wayfair recommends it, Etsy recommends photos of at least 2,000 px, and it zooms well everywhere.',
  'body': [
   ('Who recommends 2,000 px', [['Wayfair: 2000 x 2000 px recommended.', 'Etsy: photos at least 2,000 px wide and high recommended.', 'It is above Walmart\'s 1500 px zoom minimum and Google\'s 1500 px recommendation.']]),
   ('Make one', [['Start from a photo of at least about 1350 px on its longest side. Any recent phone photo is enough.', 'Remove the background, pick Square 1:1 and set Product size.', 'Download as JPG. The file is usually well under 1 MB on white.']]),
   ('Is it too big for my store?', ['Most store builders resize images for each screen. Shopify, Squarespace and Wix make smaller versions for you, so a 2000 px upload is fine. If your own website does not resize images, 1600 px may load faster.']),
   ('Size', [SIZE_NOTE])],
  'faq': [('Is 2000 x 2000 good for Amazon?', 'Yes. It is well above the 1,000 px Amazon needs for zoom.'),
          ('How big is a 2000 x 2000 JPG?', 'Usually a few hundred KB for a product on white, well under every marketplace limit we checked.')],
  'links': ['image-requirements/wayfair', 'etsy-listing-image-editor', 'guides/compress-product-images']},

 {'slug': '3000x3000-product-image', 'name': '3000 x 3000 product images', 'img': None,
  'title': '3000 x 3000 Product Images for Wix Stores and Big Zoom',
  'desc': 'Make 3000 x 3000 px product images: the minimum listed on Wix\'s product image help page, and a size for detailed zoom. What photo you need to start from.',
  'lead': 'Wix\'s product image help page lists a minimum resolution of 3000 x 3000 pixels. Large images also help with detailed zoom on jewelry, fabric and electronics.',
  'body': [
   ('Who needs 3,000 px', [['Wix Stores: 3000 x 3000 px minimum on its product image help page.', 'Detailed products where shoppers zoom a lot, such as jewelry, watches and fabrics.', 'Print use, such as catalogs and flyers.']]),
   ('Start from a big photo', [['You need a photo of at least about 2000 px on its longest side. Most phone cameras take 3000 to 4000 px photos.', 'Do not send the photo through a chat app first: it is often shrunk.', 'Use a tripod or rest the phone, because blur shows at this size.']]),
   ('Make one', [['Remove the background and choose Square 1:1.', 'Set Product size and the background.', 'Download as JPG. Downloads go up to 4000 px, so a 2000 px or larger photo gives at least 3000 px.']]),
   ('Size', [SIZE_NOTE])],
  'faq': [('Can RemoveTheBG export 3000 px images?', 'Yes. Downloads go up to 4000 px, depending on your photo\'s size.'),
          ('Will a 3000 px image slow down my store?', 'Wix shows images as AVIF on the live site and makes smaller versions for each screen, so shoppers do not download the full file.')],
  'links': ['image-requirements/wix', 'product-photos/jewelry', 'guides/product-image-size-for-zoom']},

 {'slug': 'black-background-product-photo', 'name': 'Black background product photos', 'img': 'skincare',
  'title': 'Black Background Product Photos: Make Them from Any Photo',
  'desc': 'Put any product on a black or dark background: when it works (luxury, jewelry, gadgets), how to avoid a halo around edges, and which settings to use.',
  'lead': 'A black or dark background makes metal, glass and bright colors stand out and gives a luxury feel. You do not need a black backdrop: shoot on any plain background and replace it.',
  'body': [
   ('When black works', [['Jewelry, watches and metal, which shine against dark.', 'Gadgets and electronics with lights or glossy surfaces.', 'Perfume and premium cosmetics.', 'Banners and social posts for a night or premium look.']]),
   ('When it does not', [['Marketplace main images that require white, such as Amazon, Walmart and TikTok Shop.', 'Dark products, which disappear on black.', 'Etsy thumbnails in a mostly light grid, where black stands out but may not match your shop.']]),
   ('Make one', [['Remove the background from your photo.', 'Pick the custom color and set it to black, or a very dark gray such as #111111, which looks richer on screens.', 'Or pick the night gradient for a dark blue-gray look.', 'Turn Soft shadow off: a dark shadow on black is invisible.', 'Download as JPG.']]),
   ('Avoid a light halo', ['If you shot on a white background, a thin light edge can show on black. Zoom in and use the Erase brush along the edge. Shooting on a mid-gray background avoids it.'])],
  'faq': [('Can I use a black background on Amazon?', 'Not for the main image: Amazon asks for pure white. Extra images can use other backgrounds.'),
          ('Why is there a white line around my product on black?', 'It is leftover from a white background in the photo. Erase it along the edge, or shoot on gray next time.')],
  'links': ['product-photos/jewelry', 'product-photos/watches', 'guides/photograph-black-products']},

 {'slug': 'gray-background-product-photo', 'name': 'Gray background product photos', 'img': 'camera',
  'title': 'Gray Background Product Photos: Studio Look for Any Product',
  'desc': 'Put products on a light or mid gray background for a calm studio look: which grays work, when gray beats white, and when marketplaces still need white.',
  'lead': 'Light gray is the classic studio background: calmer than white, it shows white and silver products better and makes a store feel consistent and premium.',
  'body': [
   ('Grays that work', [['Very light gray, such as #F2F2F2: almost white, but white products still show their edges.', 'Light gray, such as #E5E7EB: a calm studio look for most products.', 'Mid gray, such as #9CA3AF: for metal and glass, which can look flat on white.']]),
   ('When gray beats white', [['White products, such as sneakers, mugs and packaging.', 'Silver and chrome items.', 'Your own store, where a consistent gray grid looks premium.']]),
   ('When white is required', ['Amazon, Walmart and TikTok Shop want pure white main images. Very light gray is not pure white and can fail a white-background check. Make a white version for those from the same cutout.']),
   ('Make one', [['Remove the background.', 'Pick the custom color and enter your gray.', 'Keep Soft shadow on: shadows look natural on gray.', 'Use the same gray for every product and write it down in your style guide.', 'Download as JPG.']])],
  'faq': [('Is light gray allowed on Amazon?', 'Not for the main image, which must be pure white (RGB 255). Use gray for your own store or extra images.'),
          ('What is the best gray for product photos?', 'A very light gray like #F2F2F2 for most stores; a mid gray for metal and glass.')],
  'links': ['guides/photograph-white-products', 'guides/pure-white-background-rgb-255', 'image-requirements/woocommerce']},

 {'slug': 'gradient-background-product-photo', 'name': 'Gradient background product photos', 'img': 'bottle',
  'title': 'Gradient Background Product Photos for Social and Ads',
  'desc': 'Put any product on a soft gradient background (sky, peach, mint or night) for social posts, ads and Pinterest. When gradients work and when to use white.',
  'lead': 'A soft gradient makes a product look photographed in a studio with colored light. It is a quick way to make social posts and ads stand out from plain white catalog photos.',
  'body': [
   ('The four gradients', [['Sky: light blue, fresh and clean; suits tech and summer products.', 'Peach: warm pink and orange; suits beauty, skincare and fashion.', 'Mint: soft green; suits natural, health and kitchen products.', 'Night: dark blue-gray; suits premium items and metal.']]),
   ('Where gradients work', [['Instagram, Facebook and TikTok posts and stories.', 'Pinterest, where Pinterest adds a faint tint over pure white backgrounds.', 'Banners and email images.', 'Your own store, if every product uses the same gradient.']]),
   ('Where to avoid them', ['Marketplace main images that require pure white. Keep gradients for extra images, social posts and your own site.']),
   ('Make one', [['Remove the background.', 'Pick one of the four gradient swatches.', 'Choose Portrait 4:5 for posts or Story 9:16 for stories.', 'Leave Soft shadow on so the product sits in the scene.', 'Download as JPG.']]),
   ('Match the product', ['Pick a gradient that contrasts with the product: a peach product disappears on peach. Try two or three and compare; changing the background after the cutout costs no extra credit.'])],
  'faq': [('Can I make my own gradient colors?', 'The editor has four gradients and any solid custom color. For other gradients, download a transparent PNG and place it on your gradient in a design tool.'),
          ('Are gradient backgrounds allowed on marketplaces?', 'Not for main images where pure white is required. They are fine for extra images on most marketplaces.')],
  'links': ['image-requirements/pinterest', 'tools/story-9x16-product-image', 'guides/white-background-vs-lifestyle-photos']},

 {'slug': 'warm-neutral-background-product-photo', 'name': 'Cream and beige background product photos', 'img': 'handbag',
  'title': 'Cream and Beige Background Product Photos for Handmade Shops',
  'desc': 'Put products on a cream, beige or warm off-white background: the look many handmade, candle and home decor shops use. Colors to try and when to use white.',
  'lead': 'Warm neutral backgrounds such as cream, beige and sand feel softer and more personal than pure white. They suit handmade goods, candles, home decor and leather.',
  'body': [
   ('Colors to try', [['Cream: #F7F1E8', 'Warm off-white: #FAF7F2', 'Sand: #E8DCCB', 'Light linen: #EFE8DE', 'Pick one and use it on every product, so your shop looks planned.']]),
   ('Who it suits', [['Etsy and handmade shops.', 'Candles, ceramics and home decor.', 'Leather goods and natural materials.', 'Pinterest, where pure white gets a faint gray tint.']]),
   ('Make one', [['Remove the background.', 'Pick the custom color and enter your cream or beige.', 'Keep Soft shadow on: warm backgrounds with a soft shadow look like a real tabletop.', 'Choose Square 1:1 or, for Etsy, Landscape 16:9 or Original shape.', 'Download as JPG.']]),
   ('When to use white instead', ['Marketplace main images on Amazon, Walmart and TikTok Shop need pure white. Make a white copy for those from the same cutout.'])],
  'faq': [('Is a cream background good for Etsy?', 'Etsy does not require white, and many handmade shops use warm neutrals. Use the same color on every listing.'),
          ('What hex code is cream?', 'There is no single cream. #F7F1E8 and #FAF7F2 are good starting points; choose one that flatters your products.')],
  'links': ['etsy-listing-image-editor', 'product-photos/candles', 'product-photos/handbags']},

 {'slug': 'add-white-background-to-png', 'name': 'Add a white background to a PNG', 'img': None,
  'title': 'Add a White Background to a Transparent PNG (PNG to JPG)',
  'desc': 'Turn a transparent PNG into a JPG on pure white, or any color, so it shows correctly on Etsy, Newegg and marketplaces that need white. Product centered.',
  'lead': 'Transparent PNGs do not always show well: Etsy shows transparent areas as black, Newegg\'s item feed takes JPG but not PNG, and Amazon and Walmart want a pure white background. Here is how to put a PNG on white.',
  'body': [
   ('Why add a background', [['Etsy shows transparent PNGs on black.', 'Newegg\'s item feed lists JPG, JPEG and GIF, not PNG.', 'Amazon, Walmart and TikTok Shop ask for a pure white main image.', 'Some apps and chat tools show transparency as black or a checkerboard.']]),
   ('Do it in the editor', [['Add your PNG. If it is already cut out, the editor still processes it as a photo, which uses 1 credit.', 'Pick white, or another color.', 'Choose a shape such as Square 1:1 and set Product size, so the product is centered with the right margin.', 'Download as JPG. The JPG is flattened on your background.']]),
   ('A free way for simple cases', ['If your PNG is already a clean cutout and you only need white behind it, most image apps can do it: open the PNG and export or save it as JPG, choosing a white background if asked. Use the editor when you also need the product centered, resized, on a color or with a shadow.']),
   ('Check the result', ['Open the JPG and look at the edges. Semi-transparent edges on a PNG can leave a faint dark or light fringe on white. If you see one, use the Erase brush in the editor and download again.'])],
  'faq': [('Why does my PNG show a black background?', 'Some sites and apps, including Etsy, show transparent areas as black. Put a solid background behind it and save as JPG.'),
          ('Does adding a white background lose quality?', 'No visible loss at normal JPG quality. The editor saves JPG at high quality.')],
  'links': ['guides/transparent-png-vs-jpg', 'etsy-listing-image-editor', 'image-requirements/newegg']},

 {'slug': 'center-product-in-photo', 'name': 'Center a product in a photo', 'img': 'camera',
  'title': 'Center a Product in a Photo with Even Margins, Automatically',
  'desc': 'Center any product perfectly in its image with even margins and the same size across your catalog. Square, portrait or landscape, in one click.',
  'lead': 'Products shot by hand are rarely centered, and every photo ends up at a different size. Removing the background lets the editor find the product\'s edges and place it exactly in the middle.',
  'body': [
   ('How it works', [['The editor removes the background and finds the product\'s outline.', 'You choose a shape: Square 1:1, Portrait 4:5, Story 9:16 or Landscape 16:9.', 'The product is placed in the center and scaled so its longest side matches Product size, such as 85%.', 'Every photo in a batch gets the same treatment, so products line up in your grid.']]),
   ('Why manual cropping fails', [['Cropping keeps the old background, which is rarely even.', 'It is hard to get the same margin on every photo by eye.', 'A product near the photo\'s edge cannot be centered without cutting it.']]),
   ('Tips', [['Leave space around the product when you shoot, so nothing is cut off at the edge of the original photo.', 'Use the same Product size for every item of a similar type.', 'For products with a long strap, cable or handle, check that the main body still looks centered; tuck long parts in when you shoot if needed.']]),
   ('Size', [SIZE_NOTE])],
  'faq': [('Does the editor center the product automatically?', 'Yes, when you choose a shape. With Original shape, the photo keeps its own framing.'),
          ('Can I move the product off-center?', 'Not in the editor. Download a transparent PNG and place it where you want in a design tool.')],
  'links': ['tools/square-product-photo-maker', 'guides/consistent-product-photos', 'bulk-background-remover']},
]

OURS = [('Price model', 'Pay per photo, no subscription'), ('Price', 'From ₹99 for 5 photos; ₹5 a photo in the 1,000 pack'),
        ('Free use', 'First 3 photos free (email and mobile number)'), ('Account', 'Not needed to buy'),
        ('Output size', 'Up to 4000 px, no watermark'), ('Batch', 'Up to 100 photos, one ZIP'),
        ('Your photos', 'Not kept after processing')]

COMPARE = [
 {'slug': 'remove-bg-alternative', 'name': 'remove.bg alternative', 'other': 'remove.bg',
  'title': 'remove.bg Alternative: remove.bg Now Sends You to Canva',
  'desc': 'remove.bg web addresses now send you to Canva, and its API moved to Leonardo.Ai. A pay-per-photo alternative for product photos, with no subscription.',
  'lead': 'When we checked on 29 December 2026, remove.bg\'s web addresses, including its pricing page, sent visitors to Canva. Leonardo.Ai, part of Canva, says the remove.bg API has moved to Leonardo. If you used remove.bg for product photos, here are your options.',
  'rows': [('Where it is now', 'remove.bg addresses send you to Canva; the API moved to Leonardo.Ai'), ('Background remover in Canva', 'Included with paid plans (Pro US$144 a year on Canva\'s pricing help page)'),
           ('API', 'Leonardo.Ai prepaid credit; new account and key needed'), ('Pay-as-you-go web credits', 'remove.bg credit packs are no longer offered on remove.bg')],
  'body': [
   ('What changed', ['On 29 December 2026 every remove.bg web address we opened, such as its pricing and help pages, redirected to Canva. Leonardo.Ai\'s own news page (August 2026) says the remove.bg background removal API moved to Leonardo.Ai, with new accounts, new API keys and prepaid credit. We could not open Canva\'s own announcement page, so check Canva\'s help center for details on old accounts and credits.']),
   ('Your options now', [['Canva: the background remover is included with Canva\'s paid plans, together with design tools. Good if you also design posts and ads.', 'Leonardo.Ai API: for developers who called the remove.bg API.', 'A pay-per-photo tool such as RemoveTheBG: good if you only need clean product photos now and then, without a subscription.']]),
   ('When RemoveTheBG fits', [['You sell online and need white, colored or transparent product photos in marketplace sizes.', 'You prefer paying per photo to a monthly or yearly plan.', 'You want batches of up to 100 and a ZIP, with no watermark.']]),
   ('When it does not', [['You need an API for an app or website: RemoveTheBG has no public API.', 'You want AI-generated scenes, templates and design tools: Canva and Photoroom do much more there.']])],
  'faq': [('Is remove.bg shut down?', 'remove.bg\'s web addresses now send visitors to Canva, and its API moved to Leonardo.Ai. Canva\'s help center has the details for old accounts.'),
          ('Is there a remove.bg alternative without a subscription?', 'Yes. RemoveTheBG sells credit packs: 1 credit per photo, no subscription, and the first 3 photos are free.')],
  'sources': [('Leonardo.Ai: remove.bg API is moving to Leonardo', 'https://www.leonardo.ai/news/removebg-api-leonardo'), ('Canva Help: Background remover', 'https://www.canva.com/help/background-remover/'), ('Canva Help: Canva pricing', 'https://www.canva.com/help/canva-pricing/')]},

 {'slug': 'removethebg-vs-canva', 'name': 'RemoveTheBG vs Canva', 'other': 'Canva',
  'title': 'RemoveTheBG vs Canva Background Remover: Which Fits Sellers?',
  'desc': 'Canva\'s background remover is part of its paid plans (Pro US$144 a year). RemoveTheBG is pay per photo. An honest comparison for product photos.',
  'lead': 'Canva\'s background remover is included with its paid plans, along with a full design tool. RemoveTheBG does one job, product cutouts in marketplace sizes, and you pay per photo. Here is how they compare.',
  'rows': [('Price model', 'Subscription (Pro US$144 a year, Business US$250 a year per person)'), ('Free use', 'Background remover is included with paid plans; a free trial is offered'),
           ('Batch', 'Up to 50 uploaded images per folder'), ('Size limits', 'Photos under 9 MB; over 10 MP downscaled to 10 MP'), ('Extras', 'Full design tool: templates, text, brand kits, video')],
  'body': [
   ('Choose Canva if', [['You also design social posts, ads, banners and presentations.', 'You want templates, text and brand kits in the same place.', 'You will use it every week, so a yearly plan pays off.']]),
   ('Choose RemoveTheBG if', [['You only need product cutouts on white, a color or transparent, in marketplace sizes.', 'You prefer paying per photo, with no subscription.', 'You want to buy without making an account.']]),
   ('Use both', ['Many sellers make the clean cutout in a dedicated tool, then design posts in Canva. Download a transparent PNG from RemoveTheBG and place it in your Canva design.'])],
  'faq': [('Is Canva\'s background remover free?', 'Canva\'s help page says the background remover is included with paid plans. Canva offers a free trial of its paid plans.'),
          ('How many images can Canva process at once?', 'Canva\'s help page says up to 50 uploaded images per folder.')],
  'sources': [('Canva Help: Background remover', 'https://www.canva.com/help/background-remover/'), ('Canva Help: Canva pricing', 'https://www.canva.com/help/canva-pricing/')]},

 {'slug': 'removethebg-vs-photoroom', 'name': 'RemoveTheBG vs Photoroom', 'other': 'Photoroom',
  'title': 'RemoveTheBG vs Photoroom: Product Photo Background Removal',
  'desc': 'Photoroom offers 100 free exports a month for personal use and paid plans from $7.50 a month billed yearly. RemoveTheBG is pay per photo. An honest comparison.',
  'lead': 'Photoroom is a full product photo app with AI backgrounds and shadows, on phone and web. RemoveTheBG is a simpler web tool where you pay per photo. Here is how to choose.',
  'rows': [('Price model', 'Subscription: Pro $7.50 a month billed yearly (1,000 exports a month), Max $20.99, Ultra $82.50'), ('Free use', '100 exports a month (25 a week), personal non-commercial use only'),
           ('Batch', 'Yes on all plans; exporting from batch needs Pro or higher'), ('Apps', 'iPhone, iPad, Android, web, Shopify, API'), ('Your photos', 'App images are used to train its AI by default; you can opt out')],
  'body': [
   ('Choose Photoroom if', [['You want AI-generated backgrounds, AI shadows and other AI edits.', 'You prefer a phone app, or want a Shopify integration or an API.', 'You edit many photos every month, so a plan works out cheaper per photo.']]),
   ('Choose RemoveTheBG if', [['You sell products and need clean cutouts in marketplace sizes, without extra AI scenes.', 'You use it now and then and prefer to pay per photo.', 'You do not want your photos kept: RemoveTheBG does not keep them after processing.']]),
   ('Free use for business', ['Photoroom\'s help center says its free version is for personal, non-commercial use. RemoveTheBG\'s terms do not limit its free photos or paid credits to personal use.'])],
  'faq': [('Is Photoroom free for business use?', 'Photoroom\'s help center says the free version is for personal, non-commercial use.'),
          ('Does Photoroom use my photos?', 'Its help center says app images help train its AI by default, and you can opt out in settings.')],
  'sources': [('Photoroom: Pricing', 'https://www.photoroom.com/pricing?currency=USD'), ('Photoroom Help: Free accounts', 'https://help.photoroom.com/en/articles/12523455-free-accounts'), ('Photoroom Help: Export limits', 'https://help.photoroom.com/en/articles/11828992-export-limits'), ('Photoroom Help: Does the AI learn from your images?', 'https://help.photoroom.com/en/articles/10067660-does-the-ai-learn-from-your-images')]},

 {'slug': 'removethebg-vs-adobe-express', 'name': 'RemoveTheBG vs Adobe Express', 'other': 'Adobe Express',
  'title': 'RemoveTheBG vs Adobe Express Remove Background',
  'desc': 'Adobe Express removes backgrounds one image at a time and its free access is changing; Premium is $9.99 a month. RemoveTheBG is pay per photo with batches.',
  'lead': 'Adobe Express includes a remove background tool alongside its design features. Whether it is free depends on your account right now, as Adobe is testing changes. Here is how it compares for product photos.',
  'rows': [('Price model', 'Subscription: Premium $9.99 a month; Firefly Pro $19.99 a month'), ('Free use', 'Unclear: the feature page says free with daily limits, the pricing FAQ lists it as Premium, and Adobe says it is testing changes'),
           ('Batch', 'One image at a time on the help page'), ('Uploads', 'JPG, PNG or WEBP up to 50 MB; sign-in required'), ('Extras', 'Design templates, generative fill, background generator')],
  'body': [
   ('Choose Adobe Express if', [['You already pay for Adobe and want everything in one place.', 'You want generative tools to expand or fill images.', 'You design posts, flyers and videos as well.']]),
   ('Choose RemoveTheBG if', [['You need many product photos done at once: batches of up to 100 with a ZIP.', 'You want marketplace sizes, pure white and product sizing built in.', 'You prefer to pay per photo without signing up.']]),
   ('A note on "free"', ['Adobe\'s own pages disagree on whether background removal is free, and an Adobe community manager said in November 2026 that some users may see features move to Premium as part of tests. Check what your account shows.'])],
  'faq': [('Is Adobe Express remove background free?', 'It depends on your account at the moment. Adobe\'s pages disagree, and Adobe says it is testing changes that may require Premium.'),
          ('Can Adobe Express remove backgrounds in bulk?', 'Its help page describes one image at a time.')],
  'sources': [('Adobe Express: Remove background feature page', 'https://www.adobe.com/express/feature/ai/image/remove-background'), ('Adobe Express: Pricing', 'https://www.adobe.com/express/pricing'), ('Adobe Help: Remove background', 'https://helpx.adobe.com/express/using/remove-background.html')]},

 {'slug': 'removethebg-vs-iphone-lift-subject', 'name': 'RemoveTheBG vs iPhone Lift Subject', 'other': 'iPhone Lift Subject',
  'title': 'iPhone Lift Subject vs a Background Remover for Product Photos',
  'desc': 'The iPhone can lift a subject from a photo for free. What it does well, what it does not do for product listings, and when a background remover helps.',
  'lead': 'On iPhone you can touch and hold the subject of a photo to lift it from the background, for free. It is great for stickers and quick shares. For marketplace listings you usually need more.',
  'rows': [('Price', 'Free, built into iOS'), ('Devices', 'iOS 16 or later on iPhone XS, iPhone XR or later'),
           ('How', 'Touch and hold the subject; copy, add as sticker or share'), ('Background', 'Transparent cutout'), ('Sizes and batches', 'Not stated')],
  'body': [
   ('What Lift Subject does well', [['Quick cutouts of one photo, free.', 'Stickers for Messages.', 'Copying a cutout into notes or other apps.']]),
   ('What listings need on top', [['A pure white or colored background, not transparent.', 'A set shape, such as square, with the product centered and filling about 85%.', 'The same size and look for every product.', 'A soft shadow so the product does not float.', 'Batches of many photos.']]),
   ('Use both', ['If you shoot on iPhone, you can still use RemoveTheBG in Safari on the same phone: add the original photo, pick white and square, and download. Your first 3 photos are free.'])],
  'faq': [('Is iPhone Lift Subject good enough for Amazon?', 'It makes a transparent cutout. Amazon\'s main image needs a pure white background and the product filling about 85%, which you would still need to add.'),
          ('Which iPhones can lift a subject?', 'Apple\'s page lists iOS 16 or later on iPhone XS, iPhone XR and later.')],
  'sources': [('Apple Support: Create and share photo cutouts on your iPhone', 'https://support.apple.com/en-gb/HT213459')]},

 {'slug': 'removethebg-vs-pixelcut', 'name': 'RemoveTheBG vs Pixelcut', 'other': 'Pixelcut',
  'title': 'RemoveTheBG vs Pixelcut: Background Removal for Sellers',
  'desc': 'Pixelcut gives about 3 free uses a day and Pro from $10 a month ($8 billed yearly). RemoveTheBG is pay per photo with no subscription. An honest comparison.',
  'lead': 'Pixelcut is an AI photo editor for sellers on web and phone, with subscriptions. RemoveTheBG is a web tool where you pay per photo. Here is how they compare.',
  'rows': [('Price model', 'Subscription: Pro $10 a month or $8 a month billed yearly; Business $30 or $24'), ('Free use', 'Limited, typically 3 uses a day; free exports have no watermark'),
           ('Batch', 'On paid plans: 1,000 or 2,000 batch exports a month'), ('Apps', 'Web, iPhone, Android, API'), ('Extras', 'AI backgrounds, generative fill, expand, upscaler')],
  'body': [
   ('Choose Pixelcut if', [['You want AI backgrounds, upscaling and generative edits.', 'You prefer a phone app, or want an API.', 'You edit photos every day, so a plan works out cheaper.']]),
   ('Choose RemoveTheBG if', [['You need clean cutouts in marketplace sizes and nothing more.', 'You edit photos now and then and prefer to pay per photo.', 'You want to buy without making an account.']])],
  'faq': [('Is Pixelcut free?', 'Pixelcut\'s help center says free use is limited, typically 3 uses a day, and its pricing page says free exports have no watermark.'),
          ('Does RemoveTheBG have a phone app?', 'It works in the browser on any phone, and you can add it to your home screen.')],
  'sources': [('Pixelcut: Pricing', 'https://pixelcut.ai/pricing'), ('Pixelcut Help: Usage limits', 'https://help.pixelcut.ai/article/34-usage-limits')]},
]

# RemoveTheBG's side of each comparison table, by row label.
OURS_ROW = dict(OURS)
OURS_ROW.update({
 'Apps': 'Any phone or computer browser; can be added to the home screen',
 'Extras': 'Shadow, marketplace sizes, product sizing, touch-up brushes; no AI scenes or templates',
 'Size limits': 'Downloads up to 4000 px',
 'Uploads': 'JPG, PNG or WebP; no sign-in',
 'Devices': 'Any phone or computer with a current browser',
 'How': 'Add a photo, pick a background and size, download',
 'Background': 'White, any color, 4 gradients or transparent',
 'Sizes and batches': 'Square, 4:5, 9:16, 16:9; up to 100 photos per batch',
 'API': 'No public API',
 'Where it is now': 'removethebg.com, in your browser',
 'Background remover in Canva': 'Not part of Canva; no design tools',
 'Pay-as-you-go web credits': 'Yes: credit packs from ₹99 for 5 photos, no subscription',
})
