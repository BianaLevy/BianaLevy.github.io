# Page copy from the content plan (Dec 2026). English and Hebrew.

HERO = {
 'en': dict(identity='Think in systems, design for people.',
            lead="I'm a Product Manager who sweats the decisions behind every screen. I took three products from a real-life mess to working software: I wrote the specs, designed the features and the screens, tested with real people and directed AI to build them."),
 'he': dict(identity='חושבת במערכות, מעצבת לאנשים.',
            lead='אני מנהלת מוצר שמקפידה על כל החלטה שמאחורי המסכים. לקחתי שלושה מוצרים מבלגן אמיתי לתוכנה שעובדת: כתבתי את האפיונים, עיצבתי את הפיצ׳רים והמסכים, בדקתי עם אנשים אמיתיים והנחיתי AI לבנות אותם.'),
}

# (name, claim, proof, big, small)
STRENGTHS = {
 'en': [('Spec first', 'I spec the features and screens that matter before anything is built.', 'Link Bear and TripPro each have a written product spec that every feature is checked against.', 'Spec', 'before build'),
        ('Value decides the order', 'I ship in phases, by value. Everything else waits.', "Billio doesn't move money. It splits fairly; people pay the waiter, or each other, however they like.", 'v1', 'by value'),
        ('Real people test early', 'I hand it to real users early and watch where they stop.', 'A working travel agent reviewed TripPro. His notes reshaped how bookings are handled.', 'Test', 'early, for real'),
        ('Details are the product', 'Small details decide whether people trust it.', 'A place with several menus opens on the one served right now: business lunch at noon, the bar menu at night.', '', 'down to the detail'),
        ('Design for the messy case', 'Real life is not the happy path.', 'One person had a dish and a half, another had half? The split shows 1½ and ½.', '1½', 'real life'),
        ('I decide, AI builds', 'I write the spec and make every call. AI writes the code.', 'In TripPro the assistant proposes and the traveler approves. The same split I work by.', 'AI', 'builds, I decide')],
 'he': [('אפיון קודם', 'אני מאפיינת את הפיצ׳רים והמסכים החשובים לפני שמשהו נבנה.', 'ל-Link Bear ול-TripPro יש מסמך אפיון כתוב, וכל פיצ׳ר נבדק מולו.', 'Spec', 'לפני שבונים'),
        ('הערך קובע את הסדר', 'אני משיקה בשלבים, לפי ערך. כל השאר מחכה.', 'Billio לא מעביר כסף. הוא מחלק בהגינות, ומשלמים למלצר או אחד לשני, איך שנוח.', 'v1', 'לפי ערך'),
        ('אנשים אמיתיים בודקים מוקדם', 'אני נותנת למשתמשים אמיתיים לבדוק מוקדם ורואה איפה הם נתקעים.', 'סוכן נסיעות פעיל בדק את TripPro. ההערות שלו שינו את ניהול ההזמנות.', 'Test', 'מוקדם, באמת'),
        ('הפרטים הם המוצר', 'פרטים קטנים קובעים אם סומכים על המוצר.', 'מקום עם כמה תפריטים נפתח בתפריט שמוגש עכשיו: עסקית בצהריים, תפריט בר בערב.', '', 'עד הפרט האחרון'),
        ('מעצבת למקרה המבולגן', 'במציאות, דברים לא תמיד הולכים לפי התסריט.', 'מישהו אכל מנה וחצי ומישהו חצי? החלוקה מראה 1½ ו-½.', '1½', 'החיים עצמם'),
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
 details=[("The menu that's served now.", 'A place with several menus (business lunch, wine, kids) opens on the one served at this hour.'),
          ('Shared, but not equally.', 'One person had a dish and a half, another had half? The faces show 1½ and ½, and each pays their part.'),
          ('Happy hour is a question, not a guess.', 'The lower price shows, and the table decides if it applies. Something added after a discount asks whether it gets one too.'),
          ('Hand the phone to the waiter.', 'Waiter view shows one big amount per card, couples together, and “Charged” after each one.'),
          ('No mix-ups over names.', 'Two people with the same name at a table are asked to add a last name or similar.'),
          ('The receipt checks itself.', "If the lines don't add up to the total, it's read again, more carefully.")],
 notyet=['Paying inside the app. Billio splits; people pay the waiter directly, or each other with PayBox.', 'Splitting abroad in two currencies.', 'Regular groups (“our Thursday crew”) with balances that carry over.', "A link to the restaurant's own register, instead of reading menus and receipts."],
 metrics=[('Tables closed with everyone settled', 'The job is done only when everyone has paid.'),
          ('Minutes from bill to settled', 'The pain was the twenty minutes at the end.'),
          ('Tables where every dish has an owner before paying', 'Shows the table did its job before the bill arrived.'),
          ('Menus and receipts read right the first time', 'A split is only fast if the reading is right.'),
          ('Invites that become a joined guest', 'Billio spreads one table at a time.')])
THINK['he']['billio'] = dict(
 decision='אנשים מתחלקים בחשבון בדרכים שונות, אז Billio פוגש אותם איפה שהם. בונים את השולחן מהתפריט תוך כדי הזמנה, או מצלמים את הקבלה בסוף וה-AI קורא אותה. בכל מקרה, לכל מנה יש בעלים לפני שמישהו משלם.',
 details=[('התפריט שמוגש עכשיו.', 'מקום עם כמה תפריטים (עסקית, יין, ילדים) נפתח בתפריט שמוגש בשעה הזו.'),
          ('משותף, אבל לא שווה בשווה.', 'מישהו אכל מנה וחצי ומישהו חצי? הפרצופים מראים 1½ ו-½, וכל אחד משלם את החלק שלו.'),
          ('האפי האוור זו שאלה, לא ניחוש.', 'המחיר המוזל מופיע, והשולחן מחליט אם הוא חל. מה שנוסף אחרי הנחה שואל אם גם הוא מקבל אותה.'),
          ('מעבירים את הטלפון למלצר.', 'תצוגת מלצר: סכום אחד גדול לכל כרטיס, זוגות ביחד, ו״חויב״ אחרי כל אחד.'),
          ('בלי בלבול בשמות.', 'שני אנשים עם אותו שם בשולחן מתבקשים להוסיף שם משפחה או משהו דומה.'),
          ('הקבלה בודקת את עצמה.', 'אם השורות לא מסתכמות לסכום הכולל, היא נקראת שוב, בזהירות.')],
 notyet=['תשלום בתוך האפליקציה. Billio מחלק; משלמים ישירות למלצר, או אחד לשני ב-PayBox.', 'חלוקה בחו״ל בשני מטבעות.', 'קבוצות קבועות (״החבר׳ה של חמישי״) עם יתרות שעוברות הלאה.', 'חיבור לקופה של המסעדה, במקום לקרוא תפריטים וקבלות.'],
 metrics=[('שולחנות שנסגרו כשכולם שילמו', 'העבודה נגמרת רק כשכולם שילמו.'),
          ('דקות מהחשבון ועד שכולם מסודרים', 'הכאב היה עשרים הדקות בסוף.'),
          ('שולחנות שבהם לכל מנה יש בעלים לפני התשלום', 'מראה שהשולחן עשה את העבודה לפני שהגיע החשבון.'),
          ('תפריטים וקבלות שנקראו נכון בפעם הראשונה', 'חלוקה מהירה רק כשהקריאה נכונה.'),
          ('הזמנות שהפכו לאורח שהצטרף', 'Billio מתפשט שולחן אחרי שולחן.')])

THINK['en']['linkbear'] = dict(
 decision='Saving has to take one tap, or people go back to WhatsApp. So the effort moved to after the save: a recipe becomes a recipe card, a film becomes a watch card, and a place becomes a place.',
 details=[('Recipes built for the kitchen.', 'Change the servings and the amounts convert. A recipe in parts (dough, filling, cream) opens in tabs, and cooking mode keeps the screen on.'),
          ('Where to watch, in Israel.', 'Only on the services you pay for, with trailers that actually play in Israel.'),
          ('Found in Hebrew or English.', 'Films and shows are found by either title, and search finds meaning, not just words.'),
          ('A Maps link becomes a place.', 'Share a place from Google Maps and it is saved as a place, with its name, category and tags.'),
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
 details=[('מתכונים שבנויים למטבח.', 'משנים את מספר המנות והכמויות מומרות. מתכון עם כמה חלקים (בצק, מילוי, קרם) נפתח בלשוניות, ו״מצב בישול״ משאיר את המסך דלוק.'),
          ('איפה לצפות, בישראל.', 'רק בשירותים שאתם משלמים עליהם, עם טריילרים שבאמת עובדים בישראל.'),
          ('נמצא בעברית או באנגלית.', 'סרטים וסדרות נמצאים בכל אחד מהשמות, והחיפוש מוצא משמעות, לא רק מילים.'),
          ('קישור ממפות הופך למקום.', 'משתפים מקום מגוגל מפות והוא נשמר כמקום, עם שם, קטגוריה ותגיות.'),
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
 'en': dict(cTitle="Let's build something<br>people trust.", cSub=''),
 'he': dict(cTitle='בואו נבנה משהו<br>שאנשים סומכים עליו.', cSub=''),
}
PRODLEAD = {'en': 'Each one starts with a real problem. Open a product for a tour, the system behind it, the decisions, and a short video.',
            'he': 'כל אחד מתחיל מבעיה אמיתית. בכל מוצר: סיור, המערכת שמאחוריו, ההחלטות וסרטון קצר.'}

# Product tour: taken from each app's own in-app tour (Billio "How it works", TripPro "מה אפשר לעשות כאן").
def _b(i):
    d = {'light': f'tour/billio-he-light-{i}.jpg', 'dark': f'tour/billio-he-dark-{i}.jpg', 'en_light': f'tour/billio-en-light-{i}.jpg', 'en_dark': f'tour/billio-en-dark-{i}.jpg'}
    d.update({'v_' + k: v.replace('.jpg', '.mp4') for k, v in list(d.items())}); return d
def _t(i):
    d = {'light': f'tour/trippro-light-{i}.jpg', 'dark': f'tour/trippro-dark-{i}.jpg'}
    d.update({'v_' + k: v.replace('.jpg', '.mp4') for k, v in list(d.items())}); return d
TOUR = {
 'billio': [
  (_b(0), ('Open a table', 'פותחים שולחן'), ('Pick the restaurant from the places near you, or search by name. If it has a menu online, it loads on its own.', 'בוחרים את המסעדה מהמקומות הקרובים או מחפשים בשם. אם יש לה תפריט ברשת, הוא נטען לבד.'),
   ("Nearby places come first, because you're already at the table. The menu starts loading the moment you pick.", 'המקומות הקרובים קודם, כי כבר יושבים בשולחן. התפריט מתחיל להיטען ברגע שבוחרים.')),
  (_b(1), ('Everyone joins', 'כולם נכנסים'), ('Friends scan the QR, tap a WhatsApp link or type a 4-digit code. No phone? Add them by name, by hand.', 'החברים סורקים QR, לוחצים על קישור בוואטסאפ או מקלידים קוד של 4 ספרות. למי שבלי טלפון מוסיפים שם ידנית.'),
   ('No app and no sign-up: an anonymous account, so nobody at the table is left out of the split.', 'בלי אפליקציה ובלי הרשמה: חשבון אנונימי, כדי שאף אחד בשולחן לא יישאר מחוץ לחלוקה.')),
  (_b(2), ('The menu comes to you', 'התפריט מגיע לבד'), ('Found the menu online? Share the link straight to Billio and a table opens with the whole menu ready. You can also paste a link or photograph the menu, then order with a tap.', 'מצאתם את התפריט באינטרנט? משתפים את הקישור ישר ל-Billio, ונפתח שולחן עם כל התפריט מוכן. אפשר גם להדביק קישור או לצלם את התפריט, ואז מזמינים בלחיצה.'),
   ('Menus come from wherever they live. Pages built in JavaScript are opened in a real browser on the server and read by AI.', 'התפריט מגיע מאיפה שהוא נמצא. עמודים שבנויים ב-JavaScript נפתחים בדפדפן אמיתי בשרת ונקראים ב-AI.')),
  (_b(3), ('Just the receipt? That works too', 'רק חשבונית? גם זה עובד'), ("Don't want to order through the app? At the end of the meal, photograph the receipt, every line is read for you, and you tag who had each one.", 'לא רוצים להזמין דרך האפליקציה? בסוף הארוחה מצלמים את החשבונית, כל השורות נקראות לבד, ומסמנים ליד כל שורה מי אכל.'),
   ('Two ways in, because some tables only care about the bill at the very end.', 'שתי דרכים, כי יש שולחנות שמעניין אותם רק החשבון בסוף.')),
  (_b(4), ('Who had what', 'מי אכל מה'), ('Tap a dish and pick who had it. Ordered it more than once? It stays one row, and each order remembers who it was for.', 'לוחצים על מנה ובוחרים מי אכל. הזמנתם אותה יותר מפעם אחת? היא נשארת בשורה אחת, וכל הזמנה זוכרת למי היא.'),
   ('Real tables are messy, so sharing is flexible, and every phone sees each change within a second.', 'שולחנות אמיתיים מבולגנים, אז החלוקה גמישה, וכל טלפון רואה כל שינוי תוך שנייה.')),
  (_b(5), ('Tip, and who pays what', 'טיפ, ומי משלם כמה'), ('Pick a tip and everyone sees their amount. Whoever paid for the table can get paid back with PayBox.', 'בוחרים טיפ, וכל אחד רואה כמה הוא משלם. מי ששילם על כולם יכול לקבל החזר ב-PayBox.'),
   ('The tip can be set per person, because not everyone wants to leave the same tip.', 'אפשר לקבוע טיפ לכל אחד, כי לא כולם רוצים להשאיר את אותו טיפ.')),
  (_b(6), ('Settle the bill', 'סגירת חשבון'), ('One amount per person, then “Card” or “Cash”. Leaving early? Pay here and your share is locked. At the end, slide to close the table; everything is deleted after 12 hours.', 'סכום אחד לכל אחד, ואז ״אשראי״ או ״מזומן״. יוצאים מוקדם? משלמים כאן, והחלק שלכם ננעל. בסוף מחליקים לסגירת השולחן, והכל נמחק אחרי 12 שעות.'),
   ('Privacy by default: a bill is a moment, not a record.', 'פרטיות כברירת מחדל: חשבון הוא רגע, לא רשומה.')),
 ],
 'trippro': [
  (_t(0), ('A smart plan in a minute', 'לו״ז חכם בדקה'), ("Hi, I'm the Pro! Tell me where and when, and I'll build you a whole trip, day by day.", 'היי, אני המקצוען! תגידו לי לאן ומתי, ואבנה לכם טיול שלם, יום אחרי יום.'),
   ("The AI suggests; Google verifies. A place that is closed at the planned hour doesn't enter the plan.", 'ה-AI מציע, גוגל מאמת. מקום שסגור בשעה המתוכננת לא נכנס לתוכנית.')),
  (_t(1), ('A route that makes sense on foot', 'מסלול שהגיוני ללכת בו'), ("I order each day so you walk less, and if something doesn't fit, I'll suggest a nearby alternative.", 'אני מסדר כל יום כך שתלכו מעט, ואם משהו לא מתאים, אציע לכם חלופה קרובה.'),
   ('Days are built in walking order, with meals at meal times and travel times between stops.', 'הימים נבנים בסדר הליכה, עם ארוחות בשעות ארוחה וזמני נסיעה בין התחנות.')),
  (_t(2), ('Save places from Google Maps', 'שומרים מקומות מגוגל מפות'), ("Seen a great place? Share it to me from Google Maps and I'll save it in the right trip.", 'ראיתם מקום שווה? שתפו אותו אליי מגוגל מפות, ואשמור אותו בטיול הנכון.'),
   ('Planning starts long before the trip, so saving a place has to work from wherever people find it.', 'התכנון מתחיל הרבה לפני הטיול, אז שמירת מקום צריכה לעבוד מכל מקום שבו מוצאים אותו.')),
  (_t(3), ('The trip hub', 'מרכז הטיול'), ("Flights, hotel, insurance and documents in one place, and I'll remind you before anything important.", 'טיסות, מלון, ביטוח ומסמכים אצלי במקום אחד, ואזכיר לכם לפני כל דבר חשוב.'),
   ('One place for everything the trip produces, so nobody digs through email at the airport.', 'מקום אחד לכל מה שהטיול מייצר, כדי שאף אחד לא יחפש במייל בשדה התעופה.')),
  (_t(4), ('Traveling together', 'מטיילים ביחד'), ('Going with friends? Everyone sees the same trip and comments, and I work out who pays back whom.', 'נוסעים עם חברים? כולם רואים את אותו טיול, מגיבים, ואני עושה את החשבון מי מחזיר למי.'),
   ('Roles were defined before the screens: owner, editor and viewer, and how a viewer asks for more.', 'התפקידים הוגדרו לפני המסכים: בעלים, עורך וצופה, ואיך צופה מבקש יותר.')),
  (_t(5), ('Ask me, on any screen', 'שאלו אותי, בכל מסך'), ("I'm always in the corner: ask, add a place, move a day or find a restaurant nearby.", 'אני תמיד בפינה: לשאול, להוסיף מקום, להזיז יום או למצוא מסעדה קרובה.'),
   ('It can propose changes to the plan, but nothing changes until an owner or editor approves.', 'הוא יכול להציע שינויים בתוכנית, אבל שום דבר לא משתנה עד שבעלים או עורך מאשרים.')),
  (_t(6), ('On the road, too', 'גם בדרך עצמה'), ("Raining? I have a backup plan. And you'll find the trip even without a signal.", 'יורד גשם? יש לי תוכנית חלופית. ואת הטיול תמצאו גם בלי רשת.'),
   ('A plan has to survive the real day: weather, closed places and no signal.', 'תוכנית צריכה לשרוד את היום האמיתי: מזג אוויר, מקומות סגורים ובלי קליטה.')),
 ],
}

def _l(i):
    d = {'light': f'tour/linkbear-light-{i}.jpg', 'dark': f'tour/linkbear-dark-{i}.jpg'}
    d.update({'v_' + k: v.replace('.jpg', '.mp4') for k, v in list(d.items())}); return d
TOUR['linkbear'] = [
  (_l(0), ('Save from anywhere', 'שומרים מכל מקום'), ('', ''), ('Saving has to take one tap, or people go back to WhatsApp.', 'שמירה חייבת להיות בלחיצה אחת, אחרת חוזרים לוואטסאפ.')),
  (_l(1), ('AI sorts it', 'ה-AI עושה סדר'), ('', ''), ("Showing each step instead of a spinner tells people it's working, and what it's doing.", 'להראות כל שלב במקום גלגל טעינה אומר לאנשים שזה עובד, ומה בדיוק קורה.')),
  (_l(2), ('A recipe becomes a recipe card', 'מתכון הופך לכרטיס מתכון'), ('', ''), ('A saved recipe is only useful if you can cook from it: amounts that convert, a tab for each part, and a screen that stays on.', 'מתכון שמור שווה משהו רק אם אפשר לבשל ממנו: כמויות שמומרות, לשונית לכל חלק ומסך שלא נכבה.')),
  (_l(3), ('Films and shows, enriched', 'סרטים וסדרות, עם כל המידע'), ('', ''), ('A saved title enriches itself: trailer, IMDb score, number of episodes, and where to watch it tonight.', 'כותר שנשמר מועשר לבד: טריילר, ציון IMDb, מספר פרקים, ואיפה אפשר לראות אותו הערב.')),
  (_l(4), ('Search by meaning', 'מוצאים לפי משמעות'), ('', ''), ('People remember what something was about, not what it was called.', 'אנשים זוכרים על מה זה היה, לא איך זה נקרא.')),
  (_l(5), ('A shared space', 'מרחב משותף'), ('', ''), ("A shared space uses the owner's categories, so two people don't end up with two ways of sorting.", 'מרחב משותף משתמש בקטגוריות של הבעלים, כדי ששני אנשים לא יגיעו לשתי שיטות מיון.')),
]
