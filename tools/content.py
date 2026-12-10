# Page copy from the content plan (Dec 2026). English and Hebrew.

HERO = {
 'en': dict(identity='Think in systems, design for people.',
            lead="I'm a Product Manager who sweats the decisions behind every screen. I took three products from a real-life mess to working software: I wrote the specs, designed the features and the screens, tested with real people and directed AI to build them."),
 'he': dict(identity='חושבת במערכות, מעצבת לאנשים.',
            lead='אני מנהלת מוצר שמתעכבת על ההחלטות שמאחורי כל מסך. לקחתי שלושה מוצרים מבלגן אמיתי לתוכנה שעובדת: כתבתי את האפיונים, עיצבתי את הפיצ׳רים והמסכים, בדקתי עם אנשים אמיתיים והנחיתי AI לבנות אותם.'),
}

# (name, claim, proof, big, small)
STRENGTHS = {
 'en': [('Spec first', 'I spec the features and screens that matter before anything is built.', 'Link Bear and TripPro each have a written product spec that every feature is checked against.', 'Spec', 'before build'),
        ('Value decides the order', 'I ship in phases, by value. Everything else waits, on purpose.', "Billio doesn't move money. It splits fairly, then hands off to PayBox.", 'v1', 'by value'),
        ('Real people test early', 'I hand it to real users early and watch where they stop.', 'A working travel agent reviewed TripPro. His notes reshaped how bookings are handled.', 'Test', 'early, for real'),
        ('Details are the product', 'Small details decide whether people trust it.', '₪100 split three ways is 33.34 + 33.33 + 33.33, so it always adds up.', '.01', 'every agora'),
        ('Design for the messy case', 'Real life is not the happy path.', 'A bottle is shared by everyone; a glass goes to whoever ordered it.', '1/n', 'real life'),
        ('I decide, AI builds', 'I write the spec and make every call. AI writes the code.', 'In TripPro the assistant proposes and the traveler approves. The same split I work by.', 'AI', 'builds, I decide')],
 'he': [('אפיון קודם', 'אני מאפיינת את הפיצ׳רים והמסכים החשובים לפני שמשהו נבנה.', 'ל-Link Bear ול-TripPro יש מסמך אפיון כתוב, וכל פיצ׳ר נבדק מולו.', 'Spec', 'לפני שבונים'),
        ('הערך קובע את הסדר', 'אני משיקה בשלבים, לפי ערך. כל השאר מחכה, בכוונה.', 'Billio לא מעביר כסף. הוא מחלק בהגינות ומעביר ל-PayBox.', 'v1', 'לפי ערך'),
        ('אנשים אמיתיים בודקים מוקדם', 'אני נותנת למשתמשים אמיתיים לבדוק מוקדם ורואה איפה הם נתקעים.', 'סוכן נסיעות פעיל בדק את TripPro. ההערות שלו שינו את ניהול ההזמנות.', 'Test', 'מוקדם, באמת'),
        ('הפרטים הם המוצר', 'פרטים קטנים קובעים אם סומכים על המוצר.', '₪100 בין שלושה זה 33.34 + 33.33 + 33.33, אז זה תמיד מסתכם.', '.01', 'כל אגורה'),
        ('מעצבת למקרה המבולגן', 'החיים האמיתיים הם לא התרחיש האידיאלי.', 'בקבוק מתחלק בין כולם; כוס נרשמת על מי שהזמין.', '1/n', 'החיים עצמם'),
        ('אני מחליטה, ה-AI בונה', 'אני כותבת את האפיון ומקבלת כל החלטה. ה-AI כותב את הקוד.', 'ב-TripPro העוזר מציע והמטייל מאשר. אותה חלוקה שאני עובדת לפיה.', 'AI', 'בונה, אני מחליטה')],
}

STORY = {
 'en': {'billio': "A big night out with friends. Everyone ordered, half the dishes were shared, and then the bill came: twenty minutes of calculators and “who had the wine?” Billio turns that moment into a shared live table, where every dish has an owner before anyone pays.",
        'linkbear': 'I used to save everything everywhere: a message to myself on WhatsApp, a save on Instagram, Facebook or TikTok. Then I could never find it again. Link Bear is one place for all of it, and AI does the sorting.',
        'trippro': 'I travel a lot, and every trip took hours of research: distances, opening hours, bookings spread across emails and screenshots. TripPro puts the whole trip in one place, from the first idea to the last expense.'},
 'he': {'billio': 'ערב גדול עם חברים. כל אחד הזמין, חצי מהמנות היו משותפות, ואז הגיע החשבון: עשרים דקות של מחשבונים ו״מי שתה את היין?״. Billio הופך את הרגע הזה לשולחן משותף וחי, שבו לכל מנה יש בעלים לפני שמישהו משלם.',
        'linkbear': 'פעם שמרתי הכול בכל מקום: הודעה לעצמי בוואטסאפ, שמירה באינסטגרם, בפייסבוק או בטיקטוק. ואז אף פעם לא מצאתי. Link Bear הוא מקום אחד לכל זה, וה-AI עושה את הסדר.',
        'trippro': 'אני טסה הרבה, וכל טיול לקח שעות של מחקר: מרחקים, שעות פתיחה, הזמנות מפוזרות בין מיילים וצילומי מסך. TripPro מרכז את כל הטיול במקום אחד, מהרעיון הראשון ועד ההוצאה האחרונה.'},
}

LABELS = {
 'en': dict(tab='Decisions', decision='THE KEY DECISION', details='DETAILS THAT MATTER', notyet='NOT YET, ON PURPOSE', measure="HOW I'D MEASURE IT", north='North star', tested='WHAT TESTING CHANGED'),
 'he': dict(tab='ההחלטות', decision='ההחלטה המרכזית', details='הפרטים הקטנים', notyet='עוד לא, ובכוונה', measure='איך הייתי מודדת', north='מדד הצפון', tested='מה הבדיקות שינו'),
}

THINK = {'en': {}, 'he': {}}

THINK['en']['billio'] = dict(
 decision='People split bills in different ways, so Billio meets them where they are. Build the table from the menu as you order, or snap the receipt at the end and let AI read it. Either way, every dish gets an owner before anyone pays.',
 details=[('The split always adds up.', '₪100 between three is 33.34 + 33.33 + 33.33, never 99.99.'),
          ("A bottle isn't a glass.", 'A bottle is shared by everyone by default; a glass goes to whoever ordered it.'),
          ('Happy hour is a question, not a guess.', 'The lower price shows, and the table decides if it applies. Something added after a discount asks whether it gets one too.'),
          ('Hand the phone to the waiter.', 'Waiter view shows one big amount per card, couples together, and “Charged” after each one.'),
          ('No two Dans.', 'Two people with the same name at a table are asked to tell themselves apart.'),
          ('The receipt checks itself.', "If the lines don't add up to the total, it's read again, more carefully.")],
 notyet=['Paying inside the app. Billio splits; PayBox pays.', 'Splitting abroad in two currencies.', 'Regular groups (“our Thursday crew”) with balances that carry over.', "A link to the restaurant's own register, instead of reading menus and receipts."],
 metrics=[('Tables closed with everyone settled', 'The job is done only when everyone has paid back.'),
          ('Minutes from bill to settled', 'The pain was the twenty minutes at the end.'),
          ('Dishes assigned without an edit', 'Shows whether reading and “who had it” work.'),
          ('Menus and receipts read right the first time', 'A split is only fast if the reading is right.'),
          ('Invites that become a joined guest', 'Billio spreads one table at a time.')])
THINK['he']['billio'] = dict(
 decision='אנשים מתחלקים בחשבון בדרכים שונות, אז Billio פוגש אותם איפה שהם. בונים את השולחן מהתפריט תוך כדי הזמנה, או מצלמים את הקבלה בסוף וה-AI קורא אותה. בכל מקרה, לכל מנה יש בעלים לפני שמישהו משלם.',
 details=[('החלוקה תמיד מסתכמת.', '₪100 בין שלושה זה 33.34 + 33.33 + 33.33, אף פעם לא 99.99.'),
          ('בקבוק זה לא כוס.', 'בקבוק מתחלק כברירת מחדל בין כולם; כוס נרשמת על מי שהזמין.'),
          ('האפי האוור זו שאלה, לא ניחוש.', 'המחיר המוזל מופיע, והשולחן מחליט אם הוא חל. מה שנוסף אחרי הנחה שואל אם גם הוא מקבל אותה.'),
          ('מעבירים את הטלפון למלצר.', 'תצוגת מלצר: סכום אחד גדול לכל כרטיס, זוגות ביחד, ו״חויב״ אחרי כל אחד.'),
          ('אין שני דנים.', 'שני אנשים עם אותו שם בשולחן מתבקשים להבדיל ביניהם.'),
          ('הקבלה בודקת את עצמה.', 'אם השורות לא מסתכמות לסכום הכולל, היא נקראת שוב, בזהירות.')],
 notyet=['תשלום בתוך האפליקציה. Billio מחלק, PayBox משלם.', 'חלוקה בחו״ל בשני מטבעות.', 'קבוצות קבועות (״החבר׳ה של חמישי״) עם יתרות שעוברות הלאה.', 'חיבור לקופה של המסעדה, במקום לקרוא תפריטים וקבלות.'],
 metrics=[('שולחנות שנסגרו כשכולם שילמו', 'העבודה נגמרת רק כשכולם החזירו.'),
          ('דקות מהחשבון ועד שכולם מסודרים', 'הכאב היה עשרים הדקות בסוף.'),
          ('מנות ששויכו בלי תיקון', 'מראה אם הקריאה ו״מי אכל״ עובדים.'),
          ('תפריטים וקבלות שנקראו נכון בפעם הראשונה', 'חלוקה מהירה רק כשהקריאה נכונה.'),
          ('הזמנות שהפכו לאורח שהצטרף', 'Billio מתפשט שולחן אחרי שולחן.')])

THINK['en']['linkbear'] = dict(
 decision='Saving has to take one tap, or people go back to WhatsApp. So the effort moved to after the save: a recipe becomes a recipe card, a film becomes a watch card, and a place becomes a place.',
 details=[('Recipes scale.', 'Change the servings and the amounts update. No servings written? AI estimates them. A recipe with dough, filling and cream opens in tabs.'),
          ('Where to watch, in Israel.', 'Only on the services you pay for, with trailers that actually play in Israel.'),
          ('Found in Hebrew or English.', 'Films and shows are found by either title, and search finds meaning, not just words.'),
          ('Share a picture, get the page.', 'Share a perfume photo and AI finds its page; no page means the photo becomes the card.'),
          ("You see what it's doing.", 'A new card shows each step (saved, reading, summarizing) instead of a spinner.'),
          ('Nothing breaks quietly.', "Saved offline, sent when you're back. Expired Instagram images refresh themselves. The same link isn't saved twice.")],
 notyet=["A browser extension. Phones come first, because that's where people save.", 'Reminders (“you saved this a month ago”).', 'Public collections anyone can follow.', 'Price alerts for saved products.'],
 metrics=[('Saved links opened again', 'Saving is easy; the value is finding it later.'),
          ('Saves per active user per week', 'Shows it replaced messaging myself on WhatsApp.'),
          ('Cards sorted with no manual fix', 'Shows whether AI sorting can be trusted.'),
          ('Searches that end in an opened card', 'Search has to work on the first try.'),
          ('Shared spaces with 2+ active members', 'Couples and friends are the growth loop.')])
THINK['he']['linkbear'] = dict(
 decision='שמירה חייבת להיות בלחיצה אחת, אחרת חוזרים לוואטסאפ. אז המאמץ עבר לשלב שאחרי השמירה: מתכון הופך לכרטיס מתכון, סרט לכרטיס צפייה, ומקום למקום.',
 details=[('מתכונים מתכווננים.', 'משנים את מספר המנות והכמויות מתעדכנות. לא כתוב לכמה מנות? ה-AI מעריך. מתכון עם בצק, מילוי וקרם נפתח בלשוניות.'),
          ('איפה לצפות, בישראל.', 'רק בשירותים שאתם משלמים עליהם, עם טריילרים שבאמת עובדים בישראל.'),
          ('נמצא בעברית או באנגלית.', 'סרטים וסדרות נמצאים בכל אחד מהשמות, והחיפוש מוצא משמעות, לא רק מילים.'),
          ('משתפים תמונה, מקבלים את העמוד.', 'משתפים תמונה של בושם וה-AI מוצא את העמוד שלו. אין עמוד? התמונה עצמה הופכת לכרטיס.'),
          ('רואים מה קורה.', 'כרטיס חדש מראה כל שלב (נשמר, קורא, מסכם) במקום גלגל טעינה.'),
          ('שום דבר לא נשבר בשקט.', 'נשמר בלי אינטרנט ונשלח כשהחיבור חוזר. תמונות אינסטגרם שפג תוקפן מתחדשות לבד. אותו קישור לא נשמר פעמיים.')],
 notyet=['תוסף לדפדפן. הטלפון קודם, כי שם אנשים שומרים.', 'תזכורות (״שמרת את זה לפני חודש״).', 'אוספים ציבוריים שכל אחד יכול לעקוב אחריהם.', 'התראות מחיר על מוצרים שנשמרו.'],
 metrics=[('קישורים שמורים שנפתחו שוב', 'לשמור קל; הערך הוא למצוא אחר כך.'),
          ('שמירות למשתמש פעיל בשבוע', 'מראה שהוא החליף את ההודעות לעצמי בוואטסאפ.'),
          ('כרטיסים שמוינו בלי תיקון ידני', 'מראה אם אפשר לסמוך על המיון של ה-AI.'),
          ('חיפושים שהסתיימו בכרטיס שנפתח', 'החיפוש חייב לעבוד בפעם הראשונה.'),
          ('מרחבים משותפים עם 2+ חברים פעילים', 'זוגות וחברים הם מנוע הצמיחה.')])

THINK['en']['trippro'] = dict(
 decision="An AI that plans your trip alone will send you to a museum that's closed on Mondays. In TripPro every place is checked against Google (does it exist, is it open, how far is it), and the assistant proposes changes and waits for your OK.",
 details=[('Start from the ticket.', 'Scan a flight ticket and TripPro fills in the destination, the dates and the first and last day, including the ride from the airport.'),
          ('“Your hotel · night 2 of 3.”', 'The day shows where you sleep that night, with your room. Not sure which room? Pick “this is my room”.'),
          ('One city or five.', 'Choose a route, a base with day trips, or let AI decide, and see the route drawn.'),
          ('Rain has a plan.', 'A rain plan is ready, and it says “snow” when snow is expected.'),
          ('Money in both currencies.', 'Expenses open in the local currency and the day’s city. An amount with an extra zero is flagged, not saved.'),
          ('Decide together.', 'On a shared trip everyone can like, dislike or comment on each place.')],
 tested='A working travel agent reviewed TripPro. His notes on managing bookings and the in-trip experience went into the product, and “Talk to an agent” now opens WhatsApp with the destination and dates already written.',
 notyet=['Booking and paying inside the app. Partners and payments come after the planning is loved.', 'Flight price alerts.', 'Offline maps.', 'Splitting shared trip costs. A natural link to Billio.'],
 metrics=[('Trips opened during the trip itself', 'A plan used on the road is a plan that worked.'),
          ('AI proposals accepted vs. turned down', 'Shows whether the assistant earns trust.'),
          ('Hours from new trip to a full plan', 'The pain was hours of research.'),
          ('Bookings scanned without a fix', 'Bookings in one place only work if scanning is reliable.'),
          ('Shared trips with 2+ people voting', 'Travel is a group decision.')])
THINK['he']['trippro'] = dict(
 decision='AI שמתכנן לבד ישלח אתכם למוזיאון שסגור בימי שני. ב-TripPro כל מקום נבדק מול גוגל (האם הוא קיים, האם הוא פתוח, כמה הוא רחוק), והעוזר מציע שינויים ומחכה לאישור שלכם.',
 details=[('מתחילים מהכרטיס.', 'סורקים כרטיס טיסה ו-TripPro ממלא את היעד, התאריכים ואת היום הראשון והאחרון, כולל הנסיעה מהשדה.'),
          ('״המלון שלכם · לילה 2 מתוך 3״.', 'היום מראה איפה ישנים הלילה, עם החדר שלכם. לא בטוחים באיזה חדר? בוחרים ״זה החדר שלי״.'),
          ('עיר אחת או חמש.', 'בוחרים מסלול, בסיס עם טיולי יום, או שה-AI יחליט, ורואים את המסלול מצויר.'),
          ('לגשם יש תוכנית.', 'תוכנית גשם מוכנה, והיא כותבת ״שלג״ כשצפוי שלג.'),
          ('כסף בשני מטבעות.', 'הוצאה נפתחת במטבע המקומי ובעיר של היום. סכום עם אפס מיותר מסומן ולא נשמר.'),
          ('מחליטים ביחד.', 'בטיול משותף כל אחד יכול לאהוב, לא לאהוב או להגיב על כל מקום.')],
 tested='סוכן נסיעות פעיל בדק את TripPro. ההערות שלו על ניהול הזמנות ועל החוויה בזמן הטיול נכנסו למוצר, ו״דברו עם סוכן״ פותח עכשיו וואטסאפ עם היעד והתאריכים כבר כתובים.',
 notyet=['הזמנה ותשלום בתוך האפליקציה. שותפים ותשלומים יבואו אחרי שהתכנון יאהב.', 'התראות על מחירי טיסות.', 'מפות בלי אינטרנט.', 'חלוקת הוצאות משותפות בטיול. חיבור טבעי ל-Billio.'],
 metrics=[('טיולים שנפתחים בזמן הטיול עצמו', 'תוכנית שמשתמשים בה בדרך היא תוכנית שעבדה.'),
          ('הצעות AI שאושרו מול שנדחו', 'מראה אם העוזר זוכה באמון.'),
          ('שעות מטיול חדש לתוכנית מלאה', 'הכאב היה שעות של מחקר.'),
          ('הזמנות שנסרקו בלי תיקון', 'הזמנות במקום אחד עובדות רק אם הסריקה אמינה.'),
          ('טיולים משותפים עם 2+ מצביעים', 'טיול הוא החלטה קבוצתית.')])

CONTACT = {
 'en': dict(cTitle="Let's build something<br>people trust.", cSub='Happy to walk you through any of these products, live.'),
 'he': dict(cTitle='בואו נבנה משהו<br>שאנשים סומכים עליו.', cSub='אשמח להראות לכם כל אחד מהמוצרים, בשיחה חיה.'),
}
PRODLEAD = {'en': 'Each one starts with a real problem. Open a product to see the journey, the system behind it, the decisions, and a short video.',
            'he': 'כל אחד מתחיל מבעיה אמיתית. בכל מוצר: המסע, המערכת שמאחוריו, ההחלטות וסרטון קצר.'}
