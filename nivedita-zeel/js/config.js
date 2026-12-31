/* Site configuration and content data. Plain values only: no secrets in this file (the repository is public). */
const CONFIG = {
  sheetUrl: "https://script.google.com/macros/s/AKfycby_J8fSIgpqB-BKRrj1hwfXo4XZomum3cctLgsV6J4hEsB3foKD-RkYMrXrSgcWIJDl4w/exec", // Apps Script web app (see rsvp-setup/README.md)
  whatsapp: "",                          // family WhatsApp number, country code, digits only, e.g. "919XXXXXXXXX". Used for late replies after RSVPs close.
  tz: "+05:30",                          // India Standard Time
  venue: "Kings Resort, Virpur, Gujarat",
  phase: 1,                              // 1 = invitation + RSVP. Elements with data-phase="2" or "3" stay hidden until this is raised.
  rsvpCloses: "2027-01-10T23:59:59+05:30",
  music: {ytId:"8IYOV3REzs8", volume:40}   // background music: Ritha Dhamava (YouTube video id). Remove this line to switch music off.
};

/* ---------- EVENTS ---------- (tp = Tamil parallel in English letters, ta = Tamil script, gu = Gujarati script; ta/gu are drafts to be reviewed) */
const EVENTS = [
 {d:1,t:"08:00",m:60, ic:"d1-rings",    n:"Engagement", gu:"સગાઈ",        tp:"Nichayathartham", ta:"நிச்சயதார்த்தம்",                  x:"The formal betrothal and ring exchange sealing the union of both families with traditional blessings and sweets."},
 {d:1,t:"08:30",m:60, ic:"d1-breakfast",n:"Breakfast",         x:"A delicious morning spread to kick off the celebrations."},
 {d:1,t:"12:30",m:90, ic:"d1-lunch",    n:"Lunch",             x:"A hearty festive meal served with warmth and hospitality."},
 {d:1,t:"15:00",m:60, ic:"d1-mandap",   n:"Mandap Muhurat", gu:"મંડપ મુહૂર્ત",    tp:"Pandalkal Muhurtham", ta:"பந்தல்கால் முகூர்த்தம்",              x:"Invoking Lord Ganesha and Mother Earth to bless and sanctify the sacred wedding canopy before the ceremonies begin."},
 {d:1,t:"17:00",m:90, ic:"d1-haldi",    n:"Haldi Ceremony", gu:"પીઠી વિધિ",    tp:"Nalangu / Manjal Neerattu", ta:"நலங்கு / மஞ்சள் நீராட்டு",        x:"A playful, auspicious turmeric ceremony blessing Nivedita and Zeel with radiance, joy, and protection."},
 {d:1,t:"19:30",m:60, ic:"d1-dinner",   n:"Dinner",            x:"An indulgent evening feast ahead of the musical night.", after:true},
 {d:1,t:"20:30",m:150,ic:"d1-sangeet",  n:"Sangeet & Garba", gu:"સંગીત અને ગરબા",   tp:"Sangeetha Kondattam", ta:"சங்கீத கொண்டாட்டம்",              x:"An evening of music, family performances, and joyful Gujarati Garba & Dandiya—no dance steps required, just come join the circle!"},
 {d:2,t:"08:30",m:30, ic:"d2-baarat",   n:"Baarat Entry", gu:"જાન આગમન",      tp:"Janavasam / Mappillai Azhaippu", ta:"ஜானவாசம் / மாப்பிள்ளை அழைப்பு",   x:"Zeel's grand, high-energy wedding procession arriving with music and dance, warmly welcomed by the bride's family."},
 {d:2,t:"09:00",m:60, ic:"d2-breakfast",n:"Breakfast",         x:"Refreshing morning delicacies before the sacred wedding rituals."},
 {d:2,t:"10:00",m:90, ic:"d2-hasta",    n:"Hasta Milap", gu:"હસ્તમેળાપ",       tp:"Kannikadhanam / Panigrahanam", ta:"கன்னிகாதானம் / பாணிக்கிரகணம்",     x:"The deeply sacred moment when Nivedita's parents place her hand into Zeel's, uniting the couple and both families forever."},
 {d:2,t:"11:30",m:60, ic:"d2-muhurtam", n:"Muhurtam", gu:"લગ્ન મુહૂર્ત",          tp:"Maangalya Dharanam & Saptapadi", ta:"மாங்கல்ய தாரணம் & சப்தபதி",   x:"The auspicious wedding hour as Nivedita and Zeel take their sacred vows around the holy fire."},
 {d:2,t:"12:30",m:150,ic:"d2-lunch",    n:"Wedding Lunch",     x:"A grand celebratory wedding feast for all family and friends."},
 {d:2,t:"15:00",m:60, ic:"d2-vidaai",   n:"Vidaai", gu:"વિદાય",            tp:"Ponn Azhaippu / Emotional Send-off", ta:"பொன் அழைப்பு",x:"A tender, heartfelt farewell as we bless Nivedita on her joyful journey into her new home."}
];
const DAY = {1:"2027-03-13",2:"2027-03-14"};

/* ---------- DRESS GUIDE ---------- (suggestions only; family to confirm wording) */
const DRESS = [
  {d:"Day 1 · Saturday, 13 March", items:[
    ["Engagement & Mandap Muhurat","Traditional Indian wear. Silk sarees, kurtas or sherwanis in rich colours."],
    ["Haldi","Light, comfortable clothes in yellow, pastel or white. Turmeric can stain, so pick something you don't mind."],
    ["Sangeet & Garba","Colourful festive wear that is easy to dance in. Comfortable footwear is a good idea."]
  ]},
  {d:"Day 2 · Sunday, 14 March", items:[
    ["Baarat Entry","Bright, festive and dance-friendly."],
    ["Hasta Milap, Muhurtam & Vidaai","Traditional Indian wear. Silk sarees, kurtas or sherwanis."]
  ]}
];

/* ---------- GOOD TO KNOW ---------- */
const FAQ = [
  ["Can I change my reply?","Yes. Open your personal invitation link again and update your reply until 10 January 2027."],
  ["How many people should I include?","Include everyone in your party, including yourself, in the guest count. Tell us which days you will join."],
  ["How do I get to the venue?","The Venue section has a map and directions to Kings Resort, Virpur. Travel and pickup details will be shared on this page from 10 February 2027."],
  ["Will there be more information later?","Yes. Travel help, contacts, a venue map and more will appear here as the wedding gets closer."]
];
