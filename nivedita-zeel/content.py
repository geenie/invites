"""Per-version text for the three invitations. Edit here, then run: python3 build.py

Tamil and Gujarati lines are machine-translation DRAFTS. They must be checked by
human reviewers before launch (see docs/SPEC.md, V-07).
"""

PARENTS_BRIDE = "Smt. Bhagavathi &amp; Shri Vythilingam"
PARENTS_GROOM = "Smt. Heena Kotecha &amp; Shri Jyotindrabhai Kotecha"

TAG_TA = "தமிழ் பாரம்பரியம் குஜராத்தி கொண்டாட்டங்களுடன் இணையும் இடம்"
TAG_GU = "જ્યાં તમિલ પરંપરાઓ ગુજરાતી ઉત્સવોને મળે છે"

STORY_TA = ("இரண்டு மகிழ்ச்சியான நாட்களில், தமிழ்த் திருமணத்தின் சடங்குகளும் குஜராத்தி கொண்டாட்டத்தின் "
            "வண்ணங்களும் ஒன்றிணைகின்றன. நிச்சயதார்த்தம் முதல் கர்பா & தாண்டியா வரை, புனித அக்னி சாட்சியாக "
            "எடுக்கும் உறுதிமொழிகள் முதல் உணர்ச்சிமிகு விடைபெறுதல் வரை. நீங்கள் எங்களுடன் இருப்பதை "
            "பெருமையாகக் கருதுவோம்.")
STORY_GU = ("બે આનંદમય દિવસો દરમિયાન તમિલ લગ્નની વિધિઓ અને ગુજરાતી ઉજવણીના રંગો એકસાથે આવે છે. "
            "નિશ્ચયથાર્થમથી ગરબા અને દાંડિયા સુધી, પવિત્ર અગ્નિની સાક્ષીએ લેવાતા વચનોથી લઈને ભાવુક વિદાય સુધી. "
            "તમારી હાજરી અમારા માટે સન્માનની વાત હશે.")

DUAL_TA = "நிச்சயதார்த்தம், மஞ்சள் நீராட்டு, கன்னிகாதானம், சப்தபதி"
DUAL_GU = "સંગીત અને ગરબા, જાન, હસ્તમેળાપ, વિદાય"


def blessing(who, relation):
    return ("With the divine blessings of the Almighty &amp; our elders,<br>"
            f"<b>{who}</b><br>"
            f"cordially invite you and your family to celebrate the wedding of their beloved {relation}")


VERSIONS = {
    "bride": {
        "title": "Nivedita &amp; Zeel — Wedding Invitation · 13–14 March 2027",
        "og_title": "Nivedita &amp; Zeel — Wedding Invitation",
        "description": "Join us at Kings Resort, Virpur on 13th &amp; 14th March 2027 as Tamil traditions embrace Gujarati festivities.",
        "og_description": "13th &amp; 14th March 2027 · Kings Resort, Virpur. Where Tamil traditions embrace Gujarati festivities.",
        "script": "ta",
        "gate_names": "NIVEDITA &amp; ZEEL",
        "hero_blessing": blessing(PARENTS_BRIDE, "daughter"),
        "hero_names": ('<h1 class="names">NIVEDITA</h1>\n      <div class="with">with</div>\n      <h1 class="names">ZEEL</h1>\n'
                       f'      <p class="son">(Son of {PARENTS_GROOM})</p>'),
        "footer_sign": f"<em>With love &amp; best compliments,</em><br>{PARENTS_BRIDE} &amp; Family",
    },
    "groom": {
        "title": "Zeel &amp; Nivedita — Wedding Invitation · 13–14 March 2027",
        "og_title": "Zeel &amp; Nivedita — Wedding Invitation",
        "description": "Join us at Kings Resort, Virpur on 13th &amp; 14th March 2027 as Tamil traditions embrace Gujarati festivities.",
        "og_description": "13th &amp; 14th March 2027 · Kings Resort, Virpur. Where Tamil traditions embrace Gujarati festivities.",
        "script": "gu",
        "gate_names": "ZEEL &amp; NIVEDITA",
        "hero_blessing": blessing(PARENTS_GROOM, "son"),
        "hero_names": ('<h1 class="names">ZEEL</h1>\n      <div class="with">with</div>\n      <h1 class="names">NIVEDITA</h1>\n'
                       f'      <p class="son">(Daughter of {PARENTS_BRIDE})</p>'),
        "footer_sign": f"<em>With love &amp; best compliments,</em><br>{PARENTS_GROOM} &amp; Family",
    },
    "colleagues": {
        "title": "Nivedita &amp; Zeel — You are invited · 13–14 March 2027",
        "og_title": "Nivedita &amp; Zeel are getting married",
        "description": "We would love to celebrate with you at Kings Resort, Virpur on 13th &amp; 14th March 2027.",
        "og_description": "Join us on 13th &amp; 14th March 2027 at Kings Resort, Virpur. Where Tamil traditions embrace Gujarati festivities.",
        "script": None,
        "gate_names": "NIVEDITA &amp; ZEEL",
        "hero_blessing": ("With the blessings of our families,<br>"
                          "we joyfully invite you, our colleagues and friends,<br>"
                          "to celebrate our wedding"),
        "hero_names": '<h1 class="names">NIVEDITA</h1>\n      <div class="with">with</div>\n      <h1 class="names">ZEEL</h1>',
        "footer_sign": "<em>With love &amp; gratitude,</em><br>Nivedita &amp; Zeel",
    },
}

# Script-specific blocks, filled in per version by build.py
SCRIPT_BLOCKS = {
    "ta": {
        "tag_script": f'\n      <p class="tag-script ta" lang="ta">{TAG_TA}</p>',
        "story_script": "",   # Tamil story paragraph removed by request (STORY_TA kept above for the planned audio)
        "dual_ta": f'<p class="ta" lang="ta">{DUAL_TA}</p>',
        "dual_gu": "",
    },
    "gu": {
        "tag_script": f'\n      <p class="tag-script gu" lang="gu">{TAG_GU}</p>',
        "story_script": f'<p class="script-text gu rv" lang="gu">{STORY_GU}</p>',
        "dual_ta": "",
        "dual_gu": f'<p class="gu" lang="gu">{DUAL_GU}</p>',
    },
    None: {"tag_script": "", "story_script": "", "dual_ta": "", "dual_gu": ""},
}

FONTS = {
    "ta": '<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Tamil:wght@400;500;600&display=swap" rel="stylesheet">',
    "gu": '<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Gujarati:wght@400;500;600&display=swap" rel="stylesheet">',
    None: "",
}
