# All facts for the Celebrity Events & Banquet Hall demo. Sources: ../notes.md
NAME='Celebrity Events & Banquet Hall'; SHORT='Celebrity Events'
STREET='10750 Atlantic Blvd, Suite 8'; CITY='Jacksonville'; REGION='FL'; ZIP='32225'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
PHONE='(904) 304-5554'; TEL='tel:+19043045554'
TEXT='(904) 610-1069'; SMS='sms:+19046101069'
EMAIL='events@celebritybanquethalls.com'
CID='4135186634357391151'; GBP=f'https://www.google.com/maps?cid={CID}'
MAP_EMBED=f'https://maps.google.com/maps?cid={CID}&z=16&output=embed'
DIRS='https://www.google.com/maps/dir/?api=1&destination=Celebrity+Events+%26+Banquet+Hall%2C+10750+Atlantic+Blvd+%238%2C+Jacksonville%2C+FL+32225'
FB='https://www.facebook.com/celebrityeventsbanquethalls'
OLD_SITE='https://www.celebritybanquethalls.com/'
LAT=30.3235903; LNG=-81.5211964
RATING=4.6; NREV=56
CAPACITY=200; PARKING='100+'; PACKAGES=3; SINCE=2000
# Google hours (office / tours). 0=Mon
HOURS=[('Monday','09:00','17:00'),('Tuesday','09:00','17:00'),('Wednesday','09:00','17:00'),('Thursday','09:00','17:00'),('Friday','09:00','17:00'),('Saturday','10:00','17:00'),('Sunday','09:00','17:00')]
HOURS_TXT=[('Mon – Fri','9 AM – 5 PM'),('Saturday','10 AM – 5 PM'),('Sunday','9 AM – 5 PM')]
CREW=[('Banquet Manager','A dedicated Banquet Manager','Your point person from the first walk-through to the last dance.'),
      ('Decor Team','A creative Decor Team','Custom decor tailored to your colors and your vision.'),
      ('Bartender','An enthusiastic Bartender','Behind the bar for the whole celebration.'),
      ('Setup Crew','A reliable Setup Crew','Tables, linens and the room set before your guests arrive.'),
      ('Cleanup Crew','A thorough Cleanup Crew','When the night ends, the crew takes it from there.')]
# Event types: from old site ("weddings, quinceaneras, sweet 16 birthday celebrations, baby showers, and corporate events") + reviews (50th birthday, receptions)
EVENTS=[('weddings','Weddings','Ceremony & reception','Say “I do” and dance all night under one roof — a ceremony room, a breathtaking bridal room and a hall for up to 200 guests.','ceremony-aisle'),
        ('quinceaneras','Quinceañeras','& Sweet 16s','Throne backdrops, grand entrances and a hall dressed in her colors, for up to 200 family and friends.','pink-throne'),
        ('celebrations','Birthdays & Showers','Milestones · baby showers','From a 50th birthday to a baby shower, the set is styled around the guest of honor.','blush-long-table'),
        ('corporate','Corporate Events','Galas · banquets · parties','Holiday parties, banquets and company celebrations with a full crew and parking for everyone.','plum-table')]
SETS=[('blush','Blush & lavender',['blush-throne','cards-table','violet-room']),
      ('blue','Royal blue & silver',['blue-arch','blue-room','guestbook']),
      ('red','Red & gold',['red-lounge','red-hall','amber-tables']),
      ('ivory','Ivory & greenery',['ivory-throne','rose-hall','teddy-tables']),
      ('plum','Plum & gold',['plum-setting','table-number','sequin-table']),
      ('emerald','Emerald night',['emerald-hall','emerald-table','gold-night'])]
REVIEWS=[
 {'name':'Lamar Rogers','stars':5,'age':'5 months ago','tag':'Wedding','text':"We loved every aspect of our wedding at celebrity events. From Ms Eleanor always being nice patient and knowledgeable throughout the whole process. She took my wife's vision and made it a reality. For the beauty and elegance that she created within that space, you would think that we paid thousands of dollars more than we did. This was money well spent."},
 {'name':'Evea Campos','stars':5,'age':'a month ago','tag':'50th birthday','text':"Where do I even begin?! Our 50th birthday celebration was everything we dreamed of and so much more, all thanks to the incredible Eleanor and her beautiful banquet hall! ❤️ From the moment we walked in, I was completely blown away! Every single detail was absolutely PERFECT! The decorations, the elegance, the atmosphere, the attention to detail — everything was beyond beautiful! You could truly see the love, passion, and dedication she poured into making our special night unforgettable. She went above and beyond to bring our vision to life, and I honestly couldn’t have asked for anything more. Our family and friends couldn’t stop talking about how gorgeous everything looked! I loved EVERY little detail, and there wasn’t a single thing I would have changed. Celebrating our 50th birthdays was such a huge milestone for us, and she helped turn it into a magical night that we will cherish forever. Thank you from the bottom of our hearts for making our celebration so incredibly special! Your talent, professionalism, creativity, and hard work did not go unnoticed. You truly outdid yourself! If you’re looking for a venue where someone genuinely cares about making your special occasion absolutely perfect, LOOK NO FURTHER! I would recommend her a thousand times over! ❤️🥂✨",
  'short':"Our 50th birthday celebration was everything we dreamed of and so much more, all thanks to the incredible Eleanor and her beautiful banquet hall! … Every single detail was absolutely PERFECT!"},
 {'name':'Tam D','stars':5,'age':'2 years ago','tag':'Wedding','text':"My wedding was everything, it was beautiful like a story book. Eleanor was excellent to work with, she was very helpful and communicative. She did such a wonderful job decorating everything was so beautiful. This venue come highly recommended by me 10/10."},
 {'name':"BiGTiME Da'Mayor",'stars':5,'age':'3 years ago','tag':'Wedding reception','text':"Excellent!!! We had our wedding reception here on New Year's Eve 2022. Everything was perfect, and everyone enjoyed themselves. Ellenor went above and beyond to make our special day that much more special. Every event I've ever been to at this venue has been top-notch. You will get exactly what you pay for and then some. 10 stars!!! The Thompson's 🖤⚜️❤️"},
 {'name':'Ashja Jossey','stars':5,'age':'3 years ago','tag':'Wedding reception','text':"Our wedding reception was absolutely perfect! Eleanor captured the vision and executed! Everything was stunning, classy, and elegant. We're so thankful it was beautiful! An experience we'll never forget! 💜✨️"},
]
SNIPPETS=["All of my guest were very impressed with the beautiful decor and service.","The owner is very easy to work with."]
FEATURES=[('Main banquet hall',f'Up to {200} guests, with seating arranged for your event — intimate to grand.'),
          ('Ceremony room','Hold the ceremony and the reception in the same venue.'),
          ('Bridal room','A breathtaking bridal room to get ready in before your entrance.'),
          ('Grand foyer','High ceilings and chandeliers greet guests the moment they arrive.'),
          ('Equipped catering room','Room for your caterer to stage and serve.'),
          ('Bar','A built-in bar, staffed by an enthusiastic bartender with every package.'),
          ('Parking',f'More than 100 parking spots right outside.'),
          ('Accessible','Wheelchair-accessible entrance, parking and restroom.'),
          ('Wi-Fi','Wireless internet throughout the venue.'),
          ('Easy to reach','Close to I-295, with hotels nearby for out-of-town guests.')]
FAQ=[('How many guests does the hall hold?','The main banquet hall hosts up to 200 guests. It works just as well for a 50-guest wedding as a 200-guest quinceañera.'),
     ('What comes with every package?','All packages come with a dedicated Banquet Manager, a creative Decor Team, an enthusiastic Bartender, a reliable Setup Crew and a thorough Cleanup Crew.'),
     ('How many packages are there?','There are three packages to fit different events and budgets. Call or text for the pricing guide.'),
     ('Can we bring our own caterer and DJ?','Yes. Celebrity Events has an open vendor policy: bring your favorite vendors, or ask for the team’s top picks. Outside catering is welcome and there is an equipped catering room.'),
     ('Can you match our colors and theme?','Yes. The decor team tailors custom decor to your colors and your vision, from blush and lavender to royal blue, red and gold, or emerald.'),
     ('Is there a ceremony space and a bridal room?','Yes. There is a ceremony room and a bridal room, so your wedding day can happen in one place.'),
     ('How much parking is there?','More than 100 parking spots, right at the venue.'),
     ('Is the venue accessible?','Yes. The entrance, parking lot and restroom are wheelchair accessible.'),
     ('What kinds of events do you host?','Weddings and receptions, quinceañeras, Sweet 16 celebrations, milestone birthdays, baby showers and corporate events.'),
     ('Can I text you?',f'Yes. Text {TEXT}, or call {PHONE}. The office is open Monday to Friday 9 AM–5 PM, Saturday 10 AM–5 PM and Sunday 9 AM–5 PM.'),
     ('Where are you located?',f'{ADDR}, on Atlantic Boulevard near I-295 in the Sandalwood area of Jacksonville.')]
PROCESS=[('Take 1','Call or text','Tell us the date, the occasion and your guest count.'),
         ('Take 2','Consultation & tour','Walk the hall and talk through your ideas, colors and vision.'),
         ('Take 3','Pick your package','Choose from three packages, each with the full crew.'),
         ('Take 4','Bring your vendors','Open vendor policy: your caterer, your DJ, or our top picks.'),
         ('Take 5','Showtime','The team handles setup and the logistics, so you can enjoy every minute.'),
         ('Wrap','That’s a wrap','The cleanup crew takes it from there.')]
