"""Country guides for the website. Facts come from the app's rules (rules-v1.json) and the official pages linked in each step."""

APHIS_FR = "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-france"
EU_ENTRY = "https://food.ec.europa.eu/animals/live-animal-movements/dogs-cats-and-ferrets/bringing-pet-eu-non-eu-country_en"
FR_DOGS = "https://www.service-public.gouv.fr/particuliers/vosdroits/F1839?lang=en"
CDC_LOW = "https://www.cdc.gov/importation/dogs/rabies-free-low-risk-countries.html"
CDC_IN = "https://www.cdc.gov/importation/bringing-an-animal-into-the-us/index.html"


def step(n, title, when, text, *sources):
    links = " · ".join('<a href="%s">%s</a>' % (url, name) for name, url in sources)
    return """<li><span class="num">%d</span><div><h3>%s</h3><p class="when">%s</p>%s
<p class="src">Source: %s</p></div></li>""" % (n, title, when, text, links)


FRANCE = """
<p class="crumbs"><a href="./">Home</a> / Guides</p>
<div class="guide-hero">
  <div>
    <h1>Flying to France from the US with a dog or cat</h1>
    <p class="lead">Five steps, in the right order, with the dates that matter.</p>
    <p class="updated">Checked against official sources on December 30, 2026</p>
  </div>
  <img src="assets/guide-france.jpg" width="896" height="1152" alt="Watercolor of a French Bulldog at a Paris café table, the Eiffel Tower behind him">
</div>

<div class="card"><strong>The short version:</strong> microchip first, then the rabies vaccine, then a wait of at least 21 days. Your vet completes the EU health certificate, and USDA endorses it in the 10 days before you arrive. The order matters: a rabies shot given before the microchip doesn't count.</div>

<p>This guide is for people flying from the United States to France with up to five of their own dogs or cats, not for sale or a change of owner.</p>

<h2>The five steps</h2>
<ol class="steps">
""" + step(1, "Microchip", "Before the rabies vaccine",
    "<p>Your pet needs a microchip that meets the ISO 11784 and 11785 standards, usually 15 digits. If yours is a different type, ask your vet: you may need a second chip or your own scanner.</p>",
    ("USDA APHIS", APHIS_FR)) + step(2, "Rabies vaccine", "At 12 weeks old or later",
    "<p>The vaccine must still be valid on the day you arrive. USDA notes that Nobivac NXT Rabies does <strong>not</strong> meet EU rules, so ask your vet which product they use.</p>",
    ("European Commission", EU_ENTRY), ("USDA APHIS", APHIS_FR)) + step(3, "Wait at least 21 days", "Counted from the first valid rabies shot",
    "<p>Some vaccine makers ask for longer, for example 30 days. A booster given on time needs no new wait, but if the vaccine lapsed by even one day, the wait starts again.</p>",
    ("European Commission", EU_ENTRY), ("USDA APHIS", APHIS_FR)) + step(4, "EU health certificate", "From 30 days before you arrive",
    "<p>A USDA-accredited vet completes the EU non-commercial health certificate. Not every vet is accredited, so check when you book. You, or someone you name in writing, must travel within five days of your pet.</p>",
    ("USDA APHIS", APHIS_FR)) + step(5, "USDA endorsement", "In the 10 days before you arrive",
    "<p>USDA has to endorse the certificate, and the printed original travels with your pet. This is the tightest window, so allow time for mailing it back.</p>",
    ("USDA APHIS", APHIS_FR)) + """
</ol>

<h2>An example: arriving Saturday, June 12</h2>
<table>
  <tr><th>What</th><th>When</th></tr>
  <tr><td>Microchip, then first rabies shot</td><td>May 22 at the very latest. A few weeks earlier is much safer.</td></tr>
  <tr><td>Vet completes the EU certificate</td><td>May 13 or later</td></tr>
  <tr><td>USDA endorses it</td><td>June 2 or later</td></tr>
  <tr><td>Arrive in France</td><td>June 12</td></tr>
</table>

<div class="card app">
  <div class="iphone"><img src="assets/app-plan.jpg" width="552" height="1200" alt="A trip to Paris in the app: each step with its dates and its official source"></div>
  <div>
    <h2>Get these dates for your own trip</h2>
    <p>Enter your travel day and the app works out every date, reminds you before each deadline and plans the way home too.</p>
    <a href="APP_STORE_URL"><img class="badge" src="assets/app-store-badge.svg" alt="Download on the App Store"></a>
    <p class="small">For iPhone, in the US and Canada. Needs a subscription or a one-time purchase; the yearly plan starts with 7 free days.</p>
  </div>
</div>

<h2>Before you book</h2>
<ul>
  <li><strong>Some dogs can't enter.</strong> Bringing a &ldquo;category 1&rdquo; dog into France is an offense. That covers pit bull, boerboel and Tosa types without a recognized pedigree. American Staffordshire Terriers, Rottweilers and pedigreed Tosas are &ldquo;category 2&rdquo;, with extra rules. <a href="FR_DOGS">Service-Public.fr</a></li>
  <li><strong>Your airline has its own rules</strong> on cabin size, weight, breeds and heat. Ask before you buy the ticket.</li>
  <li><strong>Going on to Finland, Ireland, Malta, Norway or Northern Ireland?</strong> Dogs also need a tapeworm treatment 24 to 120 hours before entering. France doesn't ask for it. <a href="EU_ENTRY">European Commission</a></li>
</ul>

<h2>Coming home to the US</h2>
<ul>
  <li><strong>Dogs:</strong> fill in the free CDC Dog Import Form, one per dog. You can do it on the day of travel. Your dog must be at least 6 months old, have a microchip and look healthy on arrival. This applies if your dog has only been in countries CDC lists as low-risk in the past 6 months. <a href="CDC_LOW">CDC</a></li>
  <li><strong>Cats:</strong> must look healthy on arrival. CDC doesn't ask for proof of rabies vaccination. Hawaii and Guam have their own rules. <a href="CDC_IN">CDC</a></li>
</ul>

<h2>Common questions</h2>
<details><summary>How early should I start?</summary><p>If your pet has no microchip or valid rabies vaccine yet, we'd start at least two months ahead. The 21-day wait can't be shortened.</p></details>
<details><summary>My dog was vaccinated before getting the microchip. What now?</summary><p>That shot doesn't count for the EU. Your pet needs the microchip, a new rabies vaccine, and then the 21-day wait.</p></details>
<details><summary>Can we visit other EU countries on the same certificate?</summary><p>Yes, for up to 6 months after you enter the EU, as long as the rabies vaccine stays valid. Dogs need the tapeworm treatment before the countries listed above.</p></details>
<details><summary>Are the steps different for cats?</summary><p>No. The five steps to France are the same for dogs and cats. Only the trip home differs.</p></details>
""".replace("FR_DOGS", FR_DOGS).replace("EU_ENTRY", EU_ENTRY).replace("CDC_LOW", CDC_LOW).replace("CDC_IN", CDC_IN)


APHIS_UK = "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-united-kingdom-great-britain-england-scotland"
APHIS_MX = "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-mexico"
APHIS_DOGS_IN = "https://www.aphis.usda.gov/pet-travel/another-country-to-us-import/dogs"
APHIS_CATS_IN = "https://www.aphis.usda.gov/pet-travel/another-country-to-us-import/cats"
APHIS_STATUS = "https://www.aphis.usda.gov/pet-travel/another-country-to-us-import/dogs/disease-status"
GOVUK = "https://www.gov.uk/bring-pet-to-great-britain"
GOVUK_ROUTES = GOVUK + "/travel-routes-pets"
GOVUK_CHIP = GOVUK + "/microchip"
GOVUK_RABIES = GOVUK + "/rabies-vaccination-and-boosters"
GOVUK_TAPEWORM = GOVUK + "/tapeworm-treatment-dogs"
GOVUK_CERT = GOVUK + "/great-britain-pet-health-certificate"
GOVUK_BANNED = "https://www.gov.uk/control-dog-public/banned-dogs"
CFIA = "https://inspection.canada.ca/en/importing-food-plants-animals/pets"
ONTARIO = "https://www.ontario.ca/laws/statute/90d16"
CDC_HIGH = "https://www.cdc.gov/importation/dogs/high-risk-countries.html"
CDC_US_VAX = "https://www.cdc.gov/importation/dogs/us-vaccinated-high-risk-countries.html"
CHECKED = "December 30, 2026"


def a(url, name):
    return '<a href="%s">%s</a>' % (url, name)


def hero(title, lead, image, alt):
    return """
<p class="crumbs"><a href="./">Home</a> / Guides</p>
<div class="guide-hero">
  <div>
    <h1>%s</h1>
    <p class="lead">%s</p>
    <p class="updated">Checked against official sources on %s</p>
  </div>
  <img src="assets/%s" width="896" height="1152" alt="%s">
</div>
""" % (title, lead, CHECKED, image, alt)


def short(text):
    return '\n<div class="card"><strong>The short version:</strong> %s</div>\n' % text


def steps(*items):
    return '<ol class="steps">\n' + "".join(step(i, *item) for i, item in enumerate(items, 1)) + "\n</ol>\n"


def rows(*lines):
    cells = lambda tag, line: "  <tr>" + "".join("<%s>%s</%s>" % (tag, c, tag) for c in line) + "</tr>"
    return "<table>\n" + "\n".join([cells("th", lines[0])] + [cells("td", l) for l in lines[1:]]) + "\n</table>\n"


def points(*items):
    return "<ul>\n" + "\n".join("  <li>%s</li>" % i for i in items) + "\n</ul>\n"


def questions(*pairs):
    return "<h2>Common questions</h2>\n" + "\n".join(
        "<details><summary>%s</summary><p>%s</p></details>" % pair for pair in pairs) + "\n"


APP_CARD = """
<div class="card app">
  <div class="iphone"><img src="assets/app-plan.jpg" width="552" height="1200" alt="A trip to Paris in the app: each step with its dates and its official source"></div>
  <div>
    <h2>Get the dates for your own trip</h2>
    <p>Enter your travel day and the app turns the steps into dates, reminds you before each deadline and links every step to its official source.</p>
    <a href="APP_STORE_URL"><img class="badge" src="assets/app-store-badge.svg" alt="Download on the App Store"></a>
    <p class="small">For iPhone, in the US and Canada. Needs a subscription or a one-time purchase; the yearly plan starts with 7 free days.</p>
  </div>
</div>
"""

DOG_HOME = ("<strong>Dogs:</strong> fill in the free CDC Dog Import Form, one per dog. You can do it on the day of travel. "
            "Your dog must be at least 6 months old, have a microchip and look healthy on arrival. This applies if your dog has "
            "only been in countries CDC lists as low-risk in the past 6 months. " + a(CDC_LOW, "CDC"))
CAT_HOME = ("<strong>Cats:</strong> must look healthy on arrival. CDC doesn't ask for proof of rabies vaccination. "
            "Hawaii and Guam have their own rules. " + a(CDC_IN, "CDC"))
AIRLINE = "<strong>Your airline has its own rules</strong> on cabin size, weight, breeds and heat. Ask before you buy the ticket."

UK = hero("Flying to the UK from the US with a dog or cat",
          "Six steps for dogs, five for cats, with the dates that matter.", "guide-uk.jpg",
          "Watercolor of a gray Scottish Fold cat in round glasses beside a red telephone box, Big Ben behind") + short(
    "microchip first, then the rabies vaccine, then a wait of at least 21 days. Your vet completes the pet health certificate and "
    "USDA endorses it in the 10 days before you arrive. Dogs also need a tapeworm treatment 24 to 120 hours before entering. "
    "And one surprise: on a normal passenger flight, pets can only enter Great Britain as cargo.") + """
<p>This guide is for people flying from the United States to England, Scotland or Wales with up to five of their own pets, not for sale or a change of owner. Northern Ireland isn't covered here.</p>

<h2>Before you buy a ticket</h2>
""" + points(
    "<strong>No pets in the cabin.</strong> Pets arrive by plane as cargo unless you fly on a chartered private plane or travel with a guide or assistance dog. Only certain routes and companies are approved, and they can change. " + a(GOVUK_ROUTES, "GOV.UK"),
    "<strong>Some dogs are banned.</strong> Pit Bull Terriers, Japanese Tosas, Dogo Argentinos, Fila Brasileiros and XL Bullies can't come in without a valid Certificate of Exemption. What counts is how the dog looks, not the breed name. " + a(GOVUK_BANNED, "GOV.UK"),
    "<strong>Travel close together.</strong> You, or someone you name in writing, must travel within five days of your pet. Otherwise different, stricter paperwork applies. " + a(APHIS_UK, "USDA APHIS"),
) + "\n<h2>The steps</h2>\n" + steps(
    ("Microchip", "Before the rabies vaccine, or on the same day",
     "<p>It should meet the ISO 11784 and 11785 standards, usually 15 digits. If yours is a different type, ask your vet: a second chip or your own scanner can solve it.</p>",
     ("GOV.UK", GOVUK_CHIP), ("USDA APHIS", APHIS_UK)),
    ("Rabies vaccine", "At 12 weeks old or later",
     "<p>The first rabies shot after the microchip counts for <strong>one year only</strong>, even if the label says three. If it's older than that, you need written proof that the booster was given within 12 months. USDA notes that Nobivac NXT Rabies isn't accepted.</p>",
     ("GOV.UK", GOVUK_RABIES), ("USDA APHIS", APHIS_UK)),
    ("Wait at least 21 days", "Counted from the day after the first valid shot",
     "<p>Some vaccine makers ask for longer, for example 30 days. A booster given on time needs no new wait.</p>",
     ("GOV.UK", GOVUK_RABIES), ("USDA APHIS", APHIS_UK)),
    ("Pet health certificate", "Best in the 10 days before you arrive",
     "<p>A USDA-accredited vet completes the non-commercial certificate for Great Britain. USDA says it's valid for 30 days after the vet signs, while GOV.UK says your pet must enter within 10 days of issue. Staying inside 10 days satisfies both.</p>",
     ("GOV.UK", GOVUK_CERT), ("USDA APHIS", APHIS_UK)),
    ("USDA endorsement", "In the 10 days before you arrive",
     "<p>USDA signs in ink and embosses the paper certificate, and that original travels with your pet. Allow time for mailing it back; your vet sends in a prepaid return label. Pack the paper rabies certificate too.</p>",
     ("USDA APHIS", APHIS_UK)),
    ("Tapeworm treatment, dogs only", "24 to 120 hours before you enter",
     "<p>A USDA-accredited vet gives the treatment, usually praziquantel, and writes the product, date and time on the certificate. It can be done before or after the USDA endorsement. Cats skip this step.</p>",
     ("GOV.UK", GOVUK_TAPEWORM), ("USDA APHIS", APHIS_UK)),
) + "\n<h2>An example: landing Saturday, June 12, 10 a.m. London time</h2>\n" + rows(
    ("What", "When"),
    ("Microchip, then first rabies shot", "May 22 at the very latest. A few weeks earlier is much safer."),
    ("Vet certificate and USDA endorsement", "June 2 or later"),
    ("Tapeworm treatment (dogs)", "Between June 7, 10 a.m. and June 11, 10 a.m. London time"),
    ("Land in the UK", "June 12"),
) + APP_CARD + "\n<h2>Coming home to the US</h2>\n" + points(DOG_HOME + " The UK isn't on CDC's high-risk list.", CAT_HOME) + "\n" + questions(
    ("Will my pet be quarantined?", "Not if every requirement is met. USDA warns that pets that don't meet them may be refused entry or quarantined at the owner's expense."),
    ("Do we need a rabies blood test?", "No. GOV.UK asks for one only when you come from a country that isn't on its list, and the US is listed."),
    ("My pet's rabies vaccine is a three-year one. Is that enough?", "Only if it isn't the first one after the microchip. The first counts for one year; boosters given on time can count for the full period on the label."),
    ("Are the steps different for cats?", "Only the last one. Cats don't need the tapeworm treatment."),
)

CANADA = hero("Crossing between the US and Canada with a dog or cat",
              "A short list for the way there, and the form people forget on the way back.", "guide-canada.jpg",
              "Watercolor of a French Bulldog in a raincoat and a Scottish Fold cat with an umbrella at Niagara Falls") + short(
    "to enter Canada, a dog or cat of 3 months or older needs a valid rabies certificate, written in English or French and signed by a vet. "
    "To come back to the US, a dog needs a CDC Dog Import Form, a microchip and to be at least 6 months old.") + """
<p>This guide is for people driving or flying between the United States and Canada with their own pets. Sales, adoptions, breeding and pets sent without you follow other rules.</p>

<h2>Going to Canada</h2>
""" + steps(
    ("Rabies vaccine", "For pets of 3 months or older",
     "<p>It must be valid on the day you cross. Pets under 3 months don't need it, but bring proof of age; for a puppy, that comes from your vet.</p>",
     ("CFIA", CFIA)),
    ("Check the certificate line by line", "Before you leave home",
     "<p>It must be readable, in English or French, and show:</p><ul><li>your pet's age, breed, sex, color and weight, and the microchip or tattoo number if there is one</li><li>the vaccination date, and the vaccine's trade name and serial number</li><li>how long the vaccine lasts; if that's missing, Canada counts one year</li><li>the vet's name and signature, and the date it was signed</li></ul>",
     ("CFIA", CFIA)),
    ("Show it at the border", "On the day",
     "<p>Dogs must also look healthy. Keep the paper within reach, not in the trunk.</p>",
     ("CFIA", CFIA)),
) + "\n<h2>Coming back to the US</h2>\n" + steps(
    ("CDC Dog Import Form", "Any time from 6 months ahead to the day you cross",
     "<p>It's free and online, one form per dog, and needed at land borders too. If your dog only goes back and forth between the US and Canada, the same receipt works for several crossings for 6 months.</p>",
     ("CDC", CDC_LOW)),
    ("Microchip and age", "Before you leave home",
     "<p>Your dog needs a microchip that a universal scanner can read, and must be at least 6 months old. A younger puppy can enter Canada, but <strong>can't come back</strong> until it reaches 6 months.</p>",
     ("CDC", CDC_LOW)),
    ("Cats: healthy on arrival", "On the day",
     "<p>Cats don't need the CDC form or proof of rabies vaccination to enter the US. Hawaii and Guam have their own rules.</p>",
     ("CDC", CDC_IN)),
) + """
<h2>If you live in Canada</h2>
<p>It's the same list in the other order. Your dog needs the CDC form, the microchip and to be 6 months old to visit the US, and your dog or cat needs the rabies certificate to go home.</p>
""" + APP_CARD + "\n<h2>Good to know</h2>\n" + points(
    "<strong>Ontario bans pit bulls.</strong> The law forbids bringing one into the province. It covers pit bull terriers, Staffordshire and American Staffordshire terriers, American pit bull terriers and dogs that look much like them. " + a(ONTARIO, "Ontario"),
    "<strong>Has your dog been elsewhere in the past 6 months?</strong> If it was in a country on CDC's high-risk list, the simple form isn't enough for the US. " + a("returning-to-the-us-with-a-dog.html", "See the guide to coming home"),
    AIRLINE,
) + "\n" + questions(
    ("Does my dog need a health certificate for Canada?", "Not when you travel together with your own dog and have the rabies certificate. USDA notes that puppies under 8 months sent without their owner do need one."),
    ("Is there a waiting period after the rabies shot?", "The Canadian Food Inspection Agency's page doesn't list one for personal pets. If the shot is very recent, ask before you travel."),
    ("What if the certificate isn't accepted?", "The agency says the owner must have the pet vaccinated within a set time and show the record to one of its offices, at the owner's expense."),
    ("Does my cat need a microchip?", "Neither page we checked asks for one. If your cat has one, the number should be on the rabies certificate."),
)

MEXICO = hero("Taking a dog or cat to Mexico from the US",
              "Easy for cats. For dogs, two screwworm certificates: one for each direction.", "guide-mexico.jpg",
              "Watercolor of a French Bulldog holding a churro in Mexico City, colorful paper flags above") + short(
    "since August 3, 2026, a dog needs a screwworm inspection certificate from a USDA-accredited vet, issued no more than 5 days before travel. "
    "To come home, it needs a second one from an authorized vet in Mexico, plus the CDC Dog Import Form. Cats need no certificate in either direction.") + """
<p>This guide is for people driving or flying from the United States to Mexico with their own pets. The screwworm is a fly whose larvae live in animals' wounds, and both countries are trying to stop it.</p>

<h2>Going to Mexico</h2>
""" + steps(
    ("Screwworm certificate, dogs only", "No more than 5 days before travel",
     "<p>Ask a USDA-accredited vet for the &ldquo;NWS Inspection Certificate for Pet Dogs&rdquo;. It doesn't need a USDA endorsement. Without it your dog can be refused or held at the border. Don't let anyone add a cat to the form: that makes it invalid.</p>",
     ("USDA APHIS", APHIS_MX)),
    ("Check your pet for wounds and ticks", "In the days before you leave",
     "<p>Dogs and cats must have no fresh or healing wounds, no fleas or ticks and no signs of contagious disease. If ticks are found, your pet is held until a lab identifies them, and you pay the costs.</p>",
     ("USDA APHIS", APHIS_MX)),
    ("Pack a clean, empty carrier", "On travel day",
     "<p>Puppy pads, newspaper, rags, toys and food left in the carrier are taken out and destroyed. You may bring only the pet food for the day you arrive.</p>",
     ("USDA APHIS", APHIS_MX)),
    ("Go to the inspection office", "When you arrive",
     "<p>Look for the OISA office of SENASICA, Mexico's animal health agency. An officer checks your pet and the certificate.</p>",
     ("USDA APHIS", APHIS_MX)),
) + "\n<h2>Coming home with a dog</h2>\n" + steps(
    ("Second screwworm certificate", "Inspection in the 5 days before you return",
     "<p>The certificate from home doesn't count. In Mexico, a government vet or a clinic vet authorized by SENASICA must inspect your dog and sign. USDA's page links to the list of authorized vets, so choose one and book before you leave home.</p>",
     ("USDA APHIS", APHIS_DOGS_IN)),
    ("CDC Dog Import Form", "Up to the day you travel",
     "<p>Free and online, one per dog. Your dog must be at least 6 months old, have a microchip and look healthy. Mexico isn't on CDC's high-risk list for dog rabies.</p>",
     ("CDC", CDC_LOW)),
) + """
<h2>Coming home with a cat</h2>
<p>Your cat must look healthy on arrival. USDA has no animal health requirements for pet cats coming from another country, and CDC doesn't ask for proof of rabies vaccination. """ + a(APHIS_CATS_IN, "USDA APHIS") + " &middot; " + a(CDC_IN, "CDC") + """</p>

<h2>An example: a dog in Canc&uacute;n, March 13 to 20</h2>
""" + rows(
    ("What", "When"),
    ("Certificate from your US vet", "March 8 or later"),
    ("Arrive in Mexico, visit the inspection office", "March 13"),
    ("Inspection by the authorized vet in Mexico", "March 15 or later"),
    ("CDC Dog Import Form", "By March 20"),
    ("Fly home", "March 20"),
) + APP_CARD + questions(
    ("Does Mexico ask for a rabies certificate?", "USDA's list of Mexico's requirements for pets coming from the US doesn't include one. We'd still keep the vaccine current and carry the certificate, because your airline may ask for it."),
    ("Does this apply if we only drive across for a day?", "Yes. USDA says all dogs, including US dogs coming back from Mexico, must meet the screwworm rule. For a day trip you need both certificates."),
    ("Can these rules change?", "Yes, and they changed several times in 2025 and 2026. Look at the USDA page again in the week you travel."),
)

HOME = hero("Coming back to the US with your dog",
            "What you need depends on where your dog has been in the past 6 months.", "guide-home.jpg",
            "Watercolor of a French Bulldog with a green suitcase in New York, the Statue of Liberty behind him") + short(
    "every dog needs a CDC Dog Import Form, a microchip and to be at least 6 months old, even a US dog coming home from vacation. "
    "If it has been in a high-risk rabies country, you also need a form that must be finished <strong>before you leave the US</strong>. "
    "If you're coming from a country with screwworm, you need a certificate from a vet there.") + """
<p>This guide is for dogs that live in the US, were vaccinated against rabies in the US and are coming home with their owner.</p>

<h2>Which documents does my dog need?</h2>
""" + rows(
    ("Coming home from", "CDC form", "US rabies certification", "Screwworm certificate"),
    ("Canada, France, UK", "Yes", "No", "No"),
    ("Mexico, Costa Rica, Jamaica", "Yes", "No", "Yes"),
    ("Türkiye", "Yes", "Yes", "No"),
    ("Brazil, Colombia, Dominican Republic, Thailand", "Yes", "Yes", "Yes"),
) + '<p class="small">Examples only, for dogs that visited no other country. Check yours on ' + a(CDC_HIGH, "CDC's high-risk list") + " and " + a(APHIS_STATUS, "USDA's country table") + """. For rabies, CDC looks at every country your dog was in during the past 6 months.</p>

<h2>Every dog</h2>
""" + steps(
    ("Microchip", "Before you travel",
     "<p>It must be readable with a universal scanner. If your dog will visit a high-risk country, the chip has to be in place before the rabies vaccine, or the vaccine doesn't count.</p>",
     ("CDC", CDC_LOW), ("CDC, high-risk", CDC_US_VAX)),
    ("At least 6 months old", "On the day you return",
     "<p>A younger puppy can't come back until it reaches 6 months, even if it left from the US.</p>",
     ("CDC", CDC_LOW)),
    ("CDC Dog Import Form", "Up to the day you travel",
     "<p>Free, online, one per dog. You get a receipt by email and can show it on your phone. From low-risk countries it's valid for 6 months and more than one trip, as long as you leave from the country on the form. From high-risk countries it's for one arrival, on the date and at the place written on it.</p>",
     ("CDC", CDC_LOW), ("CDC, high-risk", CDC_US_VAX)),
) + "\n<h2>If your dog will visit a high-risk country</h2>\n" + steps(
    ("Certification of U.S.-issued Rabies Vaccination", "Finished before your dog leaves the US",
     "<p>A USDA-accredited vet completes this CDC form and USDA endorses it. It isn't the rabies certificate you already have. If this is your dog's first rabies vaccine, it must be given at 12 weeks or older, and the form can be completed 28 days later at the earliest.</p>",
     ("CDC", CDC_US_VAX)),
) + """
<div class="card"><strong>You can't fix this one from abroad.</strong> Without it, your dog follows the rules for foreign-vaccinated dogs: a reservation at a CDC-registered animal care facility, arrival at that facility's airport and more requirements. USDA-endorsed export health certificates issued after July 31, 2025 are no longer accepted instead. """ + a(CDC_US_VAX, "CDC") + """</div>

<h2>If you're coming from a country with screwworm</h2>
""" + steps(
    ("Screwworm certificate", "Inspection in the 5 days before you travel",
     "<p>A government vet in that country must sign that your dog was inspected and is free from screwworm. In Mexico, a clinic vet authorized by SENASICA can sign too. Find the vet before you leave home.</p>",
     ("USDA APHIS", APHIS_DOGS_IN)),
) + APP_CARD + "\n<h2>Good to know</h2>\n" + points(
    "<strong>Foot-and-mouth disease.</strong> Coming from an affected country, such as Türkiye? USDA asks for no document, but bathe your dog when you arrive and keep it away from livestock for 5 days. " + a(APHIS_DOGS_IN, "USDA APHIS"),
    CAT_HOME,
    AIRLINE,
) + "\n" + questions(
    ("My dog never left North America. Do we still need the form?", "Yes, if you're crossing back into the US from Canada or Mexico. It's needed at land borders, airports and seaports."),
    ("What happens without the form?", "CDC says a dog that doesn't meet the requirements will not be allowed to enter the United States."),
    ("Can I reuse the high-risk rabies form?", "Yes. CDC accepts it for more than one trip while your dog's rabies vaccine is still valid. The import form receipt has to be new each time."),
    ("Does my dog need a photo?", "The import form asks for a recent one showing its face and body. For dogs under one year old coming from a high-risk country, it must be taken within 15 days before travel."),
)

# file name: (page title, search description, link title, link text, body, picture)
GUIDES = {
    "usa-to-france-with-a-dog-or-cat": (
        "Flying to France with a Dog or Cat from the US: Steps and Dates",
        "What your dog or cat needs to fly from the US to France: microchip, rabies vaccine, 21-day wait, EU health certificate and USDA endorsement, with dates and official sources.",
        "US to France", "Five steps for dogs and cats, with dates.", FRANCE, "guide-france.jpg"),
    "usa-to-uk-with-a-dog-or-cat": (
        "Flying to the UK with a Dog or Cat from the US: Steps and Dates",
        "What your dog or cat needs to fly from the US to England, Scotland or Wales: microchip, rabies vaccine, health certificate, tapeworm treatment and why pets fly as cargo.",
        "US to the UK", "Six steps, and why pets fly as cargo.", UK, "guide-uk.jpg"),
    "usa-to-canada-with-a-dog-or-cat": (
        "Crossing the US-Canada Border with a Dog or Cat: What You Need",
        "Rabies certificate for Canada, CDC Dog Import Form for the way back: what dogs and cats need to cross the US-Canada border by car or plane, with official sources.",
        "US and Canada", "The rabies certificate, and the form for the way back.", CANADA, "guide-canada.jpg"),
    "usa-to-mexico-with-a-dog-or-cat": (
        "Taking a Dog or Cat to Mexico from the US: Screwworm Rules and Dates",
        "Dogs now need a screwworm certificate to enter Mexico and another to come back to the US. The steps and dates for dogs and cats, from official sources.",
        "US to Mexico", "The two screwworm certificates dogs need.", MEXICO, "guide-mexico.jpg"),
    "returning-to-the-us-with-a-dog": (
        "Returning to the US with Your Dog: CDC Form and Other Documents",
        "Which documents your dog needs to come back to the US: the CDC Dog Import Form, the US rabies certification for high-risk countries and the screwworm certificate.",
        "Coming home with a dog", "Which documents, by country.", HOME, "guide-home.jpg"),
}
