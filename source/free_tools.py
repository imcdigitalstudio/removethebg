"""Free browser tools (/free-tools/<slug>/), added 29 Dec 2026. The tools run in the visitor's browser (assets/js/tools.js):
no upload and no credit. Only the checker's "Make the background pure white" button opens the paid editor.
Amazon rules: Seller Central Help, "Product image guide" (G1881), US, read on AMZ_CHECKED. Recheck before changing them.
Resizer presets come from the platform rules already checked for /image-requirements/ and /tools/ (same date).
body: sections in the guides.py format. faq: (question, answer)."""

AMZ_CHECKED = '29 December 2026'
AMZ_SRC = ('Amazon Seller Central Help: Product image guide', 'https://sellercentral.amazon.com/help/hub/reference/external/G1881?locale=en-US')

PRESETS = [  # (label, width, height)
    ('Amazon main image, 2000 x 2000', 2000, 2000),
    ('Walmart, 2200 x 2200', 2200, 2200),
    ('Etsy, 2000 x 2000', 2000, 2000),
    ('eBay, 1600 x 1600', 1600, 1600),
    ('Google Shopping, 1500 x 1500', 1500, 1500),
    ('Pinterest, 1000 x 1500', 1000, 1500),
    ('Instagram portrait 4:5, 1080 x 1350', 1080, 1350),
    ('Instagram square, 1080 x 1080', 1080, 1080),
    ('Story 9:16, 1080 x 1920', 1080, 1920),
    ('Banner 16:9, 1920 x 1080', 1920, 1080),
]

FREE_TOOLS = [
 {'slug': 'amazon-image-checker', 'kind': 'amazon', 'name': 'Amazon product image checker',
  'card': 'Upload a main image and see if it passes Amazon\'s rules: pure white, 85% fill, size and file type.',
  'title': 'Free Amazon Product Image Checker: Will It Pass?',
  'desc': 'Free Amazon main image checker: tests pure white RGB 255 background, 85% product fill, 1,000 px zoom size and file type. Runs in your browser, no upload.',
  'lead': 'Check a main image against Amazon\'s rules before you upload it: pure white background, product at 85% of the frame, size for zoom and file type. Free, and your photo stays on your device.',
  'how': ['Drop your main image in the box, or tap it to choose a photo.', 'Read the result: green passed, yellow needs a look, red will likely be rejected.',
          'If the background is not pure white, open the background remover with Amazon settings already set.', 'If only the framing is off, press Fix framing for free to get a square JPEG with the product at 85%.'],
  'body': [
   ('What the checker measures', [[
     'Background: the pixels around the edge of the photo must be pure white, RGB 255, 255, 255. Light grey from a home setup fails.',
     'Product size: how much of the frame the product fills, measured from its outline. Amazon asks for 85%.',
     'Whole product: a warning when the product touches the edge, because Amazon wants nothing cut off.',
     'Size: under 500 px on the longest side cannot be uploaded, 1,000 px or more turns on zoom, and the maximum is 10,000 px.',
     'File type: JPEG (recommended), PNG, TIFF or non-animated GIF. A CMYK JPEG gets a warning, because Amazon prefers RGB.']]),
   ('What it cannot measure', ['Some rules need a person to look: no text, logos, badges or prices on the photo, only one unit of the product, no props that are not included, no mannequin, and a single shoe facing left at 45 degrees for footwear. The checker lists these under the result so you can tick them off by eye.']),
   ('Why main images get suppressed', ['Amazon says that if a listing has no main image that meets its requirements, it may remove the listing from search until a compliant image is added. Off-white backgrounds and small products in a big white frame are the most common reasons, and both are easy to catch here before you upload.']),
   ('The rules, from Amazon', [f'We read the rules on Amazon Seller Central\'s Product image guide on {AMZ_CHECKED}. Some categories, such as adult clothing, have extra rules. Amazon can change its rules, so check Seller Central before you upload many listings.']),
  ],
  'faq': [('Is the Amazon image checker free?', 'Yes. It runs in your browser, so it costs nothing and needs no account. Only the background remover, if you choose to use it, costs credits (your first 3 photos are free).'),
          ('Is my photo uploaded?', 'No. The checker reads the photo on your device. Nothing is sent to us unless you press Make the background pure white, which opens the background remover.'),
          ('What does 85% mean?', 'Amazon asks you to show the product as 85% of the image. The checker measures the product\'s longest side against the same side of the photo.'),
          ('My photo is on white paper. Why does it fail?', 'Cameras see white paper as light grey, around 240 to 250 instead of 255. Amazon wants exactly 255, 255, 255. Removing the background and placing the product on pure white fixes it.'),
          ('Does a pass mean Amazon will accept it?', 'No checker can promise that. It tests the rules that can be measured. Check the by-eye list too, and any extra rules for your category.')],
  'related': ['image-resizer', 'image-compressor', 'amazon-product-photo-background-remover', 'white-background-product-photos']},

 {'slug': 'image-resizer', 'kind': 'resize', 'name': 'Free image resizer for product photos',
  'card': 'Resize to exact pixels with presets for Amazon, Walmart, Etsy, eBay, Instagram and more.',
  'title': 'Free Image Resizer with Marketplace Presets',
  'desc': 'Resize product photos to exact pixels for free: presets for Amazon, Walmart, Etsy, eBay, Google Shopping, Pinterest and Instagram. Fit with white, crop or stretch.',
  'lead': 'Resize photos to an exact size in your browser, with presets for the big marketplaces. Fit the photo on a background, crop to fill, and save as JPG, PNG or WebP.',
  'how': ['Pick a preset or type a width and height in pixels.', 'Choose Fit (adds background), Crop to fill, or Stretch.', 'Add one photo or many. Each is resized as soon as it is added.', 'Download each photo, or press Download all.'],
  'body': [
   ('Fit, crop or stretch?', [[
     'Fit keeps the whole photo and fills the empty space with a background colour. Best for products, because nothing is cut off.',
     'Crop to fill covers the whole frame and trims the edges. Good for lifestyle photos.',
     'Stretch forces the exact size and can squash the photo. Use it only when the shape already matches.']]),
   ('Where the presets come from', ['The marketplace sizes match the image rules on our image requirements pages, read on each platform\'s own help pages: Amazon\'s zoom needs 1,000 px or more, Walmart recommends 2200 x 2200, Etsy at least 2,000 px, eBay looks best near 1600 px, Google recommends about 1500 px, and Pinterest catalogs ask for at least 1000 x 1500.']),
   ('Do not enlarge small photos', ['Making a small photo bigger does not add detail. It only looks soft, and Amazon asks sellers not to enlarge small images. When a resize makes a photo bigger, the tool says so next to the result. Start from your camera\'s full-size photo instead.']),
   ('A white background for marketplaces', ['Fit on white only adds white around your photo. If the photo itself has a grey or busy background, remove it first in our background remover, then come back to set the size.']),
  ],
  'faq': [('Is the image resizer free?', 'Yes, with no account and no watermark. It runs in your browser.'),
          ('Are my photos uploaded?', 'No. Resizing happens on your device, so your photos never leave it.'),
          ('How many photos can I resize at once?', 'Up to 50 at a time, all to the same size.'),
          ('Which size should I use for Amazon?', 'At least 1,000 px on the longest side so zoom works. 2000 x 2000 is a safe square size. The product should fill about 85% of it.')],
  'related': ['amazon-image-checker', 'image-compressor', 'square-product-photo-maker', '2000x2000-product-image']},

 {'slug': 'image-compressor', 'kind': 'compress', 'name': 'Free image compressor (shrink file size)',
  'card': 'Make photos smaller in KB or MB for upload limits and faster store pages. Set a target size.',
  'title': 'Free Image Compressor: Reduce Photo Size in KB',
  'desc': 'Shrink JPG, PNG and WebP file size for free in your browser. Set a quality or a target size in KB, limit the width, and download. No upload, no watermark.',
  'lead': 'Make photo files smaller for upload limits and faster pages. Set a quality, or a target size in KB, and the tool finds the best quality that fits. Your photos stay on your device.',
  'how': ['Choose the output: same format, JPG or WebP.', 'Set a quality, or type a target size in KB.', 'Optionally set a maximum width to make big camera photos smaller.', 'Add your photos and download the smaller files.'],
  'body': [
   ('How much smaller can a photo get?', ['A phone photo of 3 to 6 MB often drops to a few hundred KB with no visible change, especially when you also limit the width to 2000 or 2500 px. Quality 75 to 85 is a good middle for product photos.']),
   ('JPG, PNG or WebP?', [[
     'JPG: best for photos on a background. Small files, no transparency.',
     'PNG: keeps transparency and sharp edges but makes big files. A browser cannot squeeze PNG much, so the tool keeps your original if it cannot make it smaller.',
     'WebP: smaller than JPG at the same quality and keeps transparency. Most store builders accept it, but some marketplaces do not, so check first.']]),
   ('Target size in KB', ['Some sites limit uploads, for example to 500 KB or 1 MB. Type the limit and the tool lowers the quality step by step, and the width if it must, until the file fits. Target size works with JPG and WebP.']),
  ],
  'faq': [('Is the compressor free?', 'Yes. It runs in your browser, with no account and no watermark.'),
          ('Are my photos uploaded?', 'No. Compression happens on your device.'),
          ('Will compression make my photo blurry?', 'At quality 75 or more you will rarely see a difference. Very low targets, such as under 100 KB for a big photo, can soften fine detail.'),
          ('Why did my PNG not get smaller?', 'Browsers save PNG without loss, so there is little to remove. Choose JPG or WebP output for a much smaller file. JPG puts transparent areas on white.')],
  'related': ['image-resizer', 'png-to-jpg', 'jpg-to-png', 'amazon-image-checker']},

 {'slug': 'jpg-to-png', 'kind': 'convert', 'to': 'png', 'name': 'JPG to PNG converter',
  'card': 'Turn JPG photos into PNG files, free and in your browser.',
  'title': 'Free JPG to PNG Converter (No Upload)',
  'desc': 'Convert JPG to PNG for free in your browser. Batch convert up to 50 photos, no upload, no watermark. Need a transparent PNG? Remove the background first.',
  'lead': 'Convert JPG photos to PNG in your browser, one or many at a time. The PNG keeps every pixel of your photo. Free, with no upload.',
  'how': ['Add your JPG photos.', 'Each one is converted as soon as it is added.', 'Download each PNG, or press Download all.'],
  'body': [
   ('Does PNG make a JPG transparent?', ['No. Changing the file type keeps the background that is in the photo. To get a transparent PNG of a product, the background has to be removed. Our background remover does that and downloads a transparent PNG.']),
   ('Why convert to PNG?', ['PNG saves without further loss, so it is a good format for editing a photo many times, for logos and graphics, and for sites that ask for PNG. It makes bigger files than JPG, so for a listing photo on a background, JPG is usually better.']),
  ],
  'faq': [('Is it free?', 'Yes, with no account and no watermark.'), ('Are my photos uploaded?', 'No. The conversion happens on your device.'),
          ('Will the quality get better?', 'No. Converting cannot add detail that the JPG lost. It only stops further loss from now on.')],
  'related': ['png-to-jpg', 'image-compressor', 'transparent-png-maker', 'image-resizer']},

 {'slug': 'png-to-jpg', 'kind': 'convert', 'to': 'jpg', 'name': 'PNG to JPG converter',
  'card': 'Turn PNG files into smaller JPGs. Transparent areas go on white or a colour you pick.',
  'title': 'Free PNG to JPG Converter, White Background',
  'desc': 'Convert PNG to JPG for free in your browser. Transparent areas become white (or any colour), ready for Amazon and Etsy. Batch up to 50, no upload.',
  'lead': 'Convert PNG files to JPG in your browser. JPG has no transparency, so transparent areas are filled with white or a colour you choose. Free, with no upload.',
  'how': ['Pick the background colour for transparent areas (white is the default).', 'Add your PNG files.', 'Download each JPG, or press Download all.'],
  'body': [
   ('Why marketplaces want JPG', ['Amazon recommends JPEG for product images and needs a pure white main image. Etsy shows transparent areas as black. Saving a transparent PNG as a JPG on pure white #FFFFFF avoids both problems.']),
   ('Is the white really pure white?', ['Yes. The default fill is exactly #FFFFFF, RGB 255, 255, 255. You can check the result with our Amazon image checker.']),
  ],
  'faq': [('Is it free?', 'Yes, with no account and no watermark.'), ('Are my files uploaded?', 'No. The conversion happens on your device.'),
          ('What happens to transparency?', 'JPG cannot store it, so transparent areas are filled with the colour you pick. White is the default.')],
  'related': ['jpg-to-png', 'amazon-image-checker', 'image-compressor', 'add-white-background-to-png']},
]
