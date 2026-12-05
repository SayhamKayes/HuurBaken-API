import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from inquiries.models import CallbackRequest, PropertyInquiry
from properties.models import AcquiredProperty, FAQItem, SiteMetrics, Testimonial


class Command(BaseCommand):
    help = "Seed realistic bilingual (EN/NL) test data for Huurbaken."

    def handle(self, *args, **options):
        acquisitions = [
            {
                "slug": "duesseldorf-oberkassel-altbau",
                "city": "Düsseldorf",
                "region": "Oberkassel, NRW",
                "image_key": "hero-building",
                "property_type": "multi_family",
                "units_count": 9,
                "living_area_sqm": 815,
                "annual_rent_eur": 124800,
                "closing_days": 14,
                "year_acquired": 2025,
                "title_en": "Restored 1912 Altbau Residential Building",
                "title_nl": "Karakteristiek Altbau-pand uit 1912",
                "summary_en": "Acquired directly from a retiring family owner without public listings or viewings disrupting the nine long-term households.",
                "summary_nl": "Rechtstreeks overgenomen van een particuliere eigenaar zonder openbare advertenties of bezichtigingen die de negen vaste huurders stoorden.",
                "highlight_en": "Closed in 14 days · Zero broker fees",
                "highlight_nl": "Afgerond in 14 dagen · 0% courtage",
                "display_order": 1,
            },
            {
                "slug": "hamburg-eimsbuettel-brick-house",
                "city": "Hamburg",
                "region": "Eimsbüttel",
                "image_key": "case-hamburg",
                "property_type": "multi_family",
                "units_count": 14,
                "living_area_sqm": 1180,
                "annual_rent_eur": 176400,
                "closing_days": 19,
                "year_acquired": 2025,
                "title_en": "Classic Red-Brick Multi-Family Courtyard",
                "title_nl": "Klassiek Bakstenen Meergezinspand met Binnentuin",
                "summary_en": "Purchased as-is including deferred facade maintenance and long-standing statutory tenancies. Immediate equity certainty before notarization.",
                "summary_nl": "In verhuurde staat aangekocht inclusief achterstallig gevelonderhoud en langlopende huurcontracten. Directe financieringszekerheid uit eigen middelen.",
                "highlight_en": "As-is acquisition · All 14 leases honored",
                "highlight_nl": "Overname as-is · Alle 14 huurcontracten behouden",
                "display_order": 2,
            },
            {
                "slug": "munich-bogenhausen-villa-apartments",
                "city": "Munich",
                "region": "Bogenhausen, Bavaria",
                "image_key": "case-munich",
                "property_type": "mixed_use",
                "units_count": 6,
                "living_area_sqm": 690,
                "annual_rent_eur": 138000,
                "closing_days": 21,
                "year_acquired": 2026,
                "title_en": "Six-Unit Stucco Villa & Garden Apartments",
                "title_nl": "Stadsvilla met Zes Verhuurde Appartementen",
                "summary_en": "Inherited by three siblings living across Europe; Huurbaken coordinated one transparent valuation and a single smooth notary signing.",
                "summary_nl": "Geërfd door drie familieleden in het buitenland; Huurbaken verzorgde één heldere waardering en een soepele gezamenlijke overdracht bij de notaris.",
                "highlight_en": "Inheritance sale · Single-step notary transfer",
                "highlight_nl": "Erfenisverkoop · Eén transparante overdracht",
                "display_order": 3,
            },
        ]

        for data in acquisitions:
            AcquiredProperty.objects.update_or_create(slug=data["slug"], defaults=data)

        testimonials = [
            {
                "author_name": "Willem van der Berg",
                "role_en": "Private Property Owner",
                "role_nl": "Particuliere Vastgoedeigenaar",
                "city": "Düsseldorf",
                "quote_en": "I owned my tenanted building in NRW for twenty-two years and dreaded putting it on public portals. Huurbaken gave me a binding offer within 48 hours and treated both me and my tenants with remarkable respect.",
                "quote_nl": "Ik bezat mijn verhuurde pand in Noordrijn-Westfalen tweeëntwintig jaar en zag enorm op tegen openbare verkoop. Huurbaken deed binnen 48 uur een bindend voorstel en ging uiterst respectvol om met mij en mijn huurders.",
                "property_summary_en": "9-unit residential building · Closed in 14 days",
                "property_summary_nl": "Woonpand met 9 eenheden · Afgerond in 14 dagen",
                "display_order": 1,
            },
            {
                "author_name": "Dr. Sabine Lindner",
                "role_en": "Heir & Co-Owner",
                "role_nl": "Erfgename & Mede-eigenaar",
                "city": "Hamburg",
                "quote_en": "Our inherited apartment house needed roof repairs and had long-term tenants. No bank financing contingencies, no renegotiations at the notary table — every euro agreed upfront was paid on schedule.",
                "quote_nl": "Ons geërfde appartementencomplex had dakonderhoud nodig en vaste huurders. Geen financieringsvoorbehoud, geen heronderhandeling aan de notaristafel — elke afgesproken euro werd exact op tijd voldaan.",
                "property_summary_en": "14-unit brick building · Sold as-is",
                "property_summary_nl": "Bakstenen pand met 14 eenheden · Verkocht in huidige staat",
                "display_order": 2,
            },
            {
                "author_name": "Martijn & Lotte de Vries",
                "role_en": "Cross-Border Landlords",
                "role_nl": "Particuliere Beleggers",
                "city": "Cologne / Utrecht",
                "quote_en": "Managing two rented German apartments from the Netherlands became too time-consuming. Being able to communicate in Dutch with a German principal buyer made the entire sale effortless.",
                "quote_nl": "Het beheren van twee verhuurde Duitse appartementen vanuit Nederland kostte steeds meer tijd. Dat we in het Nederlands konden schakelen met een Duitse directe koper maakte de verkoop zorgeloos.",
                "property_summary_en": "2 rented apartments · 0% brokerage commission",
                "property_summary_nl": "2 verhuurde appartementen · 0% makelaarskosten",
                "display_order": 3,
            },
        ]

        Testimonial.objects.all().delete()
        for data in testimonials:
            Testimonial.objects.create(**data)

        faqs = [
            {
                "category": "tenants",
                "question_en": "Do my tenants need to leave before I sell to Huurbaken?",
                "question_nl": "Moeten mijn huurders de woning verlaten voordat ik aan Huurbaken verkoop?",
                "answer_en": "No — never. Huurbaken specializes exclusively in buying already-rented homes and buildings. Under German tenancy law (Kauf bricht nicht Miete, § 566 BGB), we step directly into all existing lease agreements and keep your tenants' security and daily routines untouched.",
                "answer_nl": "Nee, absoluut niet. Huurbaken is volledig gespecialiseerd in het kopen van verhuurde woningen en panden. Conform het Duitse huurrecht (Kauf bricht nicht Miete, § 566 BGB) nemen wij alle lopende huurovereenkomsten één-op-één over, zodat uw huurders zorgeloos kunnen blijven wonen.",
                "display_order": 1,
            },
            {
                "category": "valuation",
                "question_en": "Are there any brokerage fees, valuation charges, or hidden costs?",
                "question_nl": "Zijn er makelaarskosten, taxatiekosten of verborgen kosten aan verbonden?",
                "answer_en": "None whatsoever. Because Huurbaken buys directly for its own long-term portfolio using our own equity, there is zero broker commission (0% Maklercourtage) and our initial valuation and written offer are 100% free and non-binding.",
                "answer_nl": "Geen enkele. Omdat Huurbaken rechtstreeks voor de eigen langetermijnportefeuille koopt met eigen kapitaal, betaalt u 0% makelaarscourtage. Onze waardebepaling en het vrijblijvende schriftelijke bod zijn volledig kosteloos.",
                "display_order": 2,
            },
            {
                "category": "process",
                "question_en": "How fast can I receive an offer and complete the notary transfer?",
                "question_nl": "Hoe snel ontvang ik een bod en kan de overdracht bij de notaris plaatsvinden?",
                "answer_en": "After you leave your contact and property details, a senior acquisition manager contacts you within 24 hours. Following a brief review of the rent roll and documents, we issue a binding offer within 48 hours and can close at a notary of your choice in as little as 14 to 21 days — or on a later date that suits your tax planning.",
                "answer_nl": "Nadat u uw gegevens achterlaat, neemt een senior acquisitiemanager binnen 24 uur persoonlijk contact op. Na een korte beoordeling van het huuroverzicht ontvangt u binnen 48 uur een bindend voorstel. De notariële overdracht kan binnen 14 tot 21 dagen plaatsvinden — of op een latere datum die u beter uitkomt.",
                "display_order": 3,
            },
            {
                "category": "legal",
                "question_en": "Will my property be advertised publicly or shown to groups of strangers?",
                "question_nl": "Wordt mijn pand openbaar geadverteerd of bezichtigd door groepen vreemden?",
                "answer_en": "Never. Discretion is the cornerstone of our model. Your property is never listed on ImmoScout24, Funda, or public portals. We conduct at most one quiet, pre-arranged technical walkthrough — protecting your privacy and avoiding unnecessary unrest among tenants or neighbors.",
                "answer_nl": "Nooit. Discretie vormt de kern van onze werkwijze. Uw pand verschijnt nergens op ImmoScout24, Funda of openbare websites. Wij plannen hooguit één rustige, vooraf afgestemde technische inspectie, zodat uw privacy én de rust van uw huurders gewaarborgd blijven.",
                "display_order": 4,
            },
            {
                "category": "valuation",
                "question_en": "Do you also buy properties with deferred maintenance or complex leases?",
                "question_nl": "Kopen jullie ook panden met achterstallig onderhoud of complexe huurcontracten?",
                "answer_en": "Yes. We acquire properties strictly 'as-is' — whether they require roof, facade, or heating modernization, have legacy below-market rents, or are part of a shared inheritance. You do not need to renovate or invest another euro before selling.",
                "answer_nl": "Ja. Wij kopen panden volledig in de huidige staat ('as-is') — ook bij achterstallig onderhoud aan dak, gevel of installaties, oude huurcontracten met lage huren of een gezamenlijke erfenis. U hoeft niets op te knappen voor de verkoop.",
                "display_order": 5,
            },
            {
                "category": "process",
                "question_en": "Which locations and property sizes does Huurbaken acquire?",
                "question_nl": "In welke regio's en welke omvang koopt Huurbaken vastgoed aan?",
                "answer_en": "We acquire rented single apartments, single-family homes, multi-family apartment buildings (Mehrfamilienhäuser), and residential-commercial portfolios across major German metropolitan regions (NRW, Hamburg, Berlin, Frankfurt, Munich, Stuttgart) as well as cross-border Dutch-German border cities.",
                "answer_nl": "Wij kopen verhuurde losse appartementen, eengezinswoningen, meergezinspanden (Mehrfamilienhäuser) en woon-winkelportefeuilles in de grote Duitse stedelijke regio's (NRW, Hamburg, Berlijn, Frankfurt, München, Stuttgart) én in de Duits-Nederlandse grensregio.",
                "display_order": 6,
            },
        ]

        FAQItem.objects.all().delete()
        for data in faqs:
            FAQItem.objects.create(**data)

        SiteMetrics.get_solo()

        # Ensure a default staff/admin login exists for the standalone Admin Panel
        User = get_user_model()
        admin_username = os.getenv("ADMIN_USERNAME", "admin").strip() or "admin"
        admin_password = os.getenv("ADMIN_PASSWORD", "Huurbaken@2026")
        admin_email = os.getenv("ADMIN_EMAIL", "admin@huurbaken.de").strip() or "admin@huurbaken.de"

        admin_user, created = User.objects.get_or_create(
            username=admin_username,
            defaults={
                "email": admin_email,
                "first_name": "Hendrik",
                "last_name": "Vermeer",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if created:
            admin_user.set_password(admin_password)
            admin_user.save()

        # Seed realistic sample inquiries & callbacks if none exist yet
        if PropertyInquiry.objects.count() == 0:
            sample_inquiries = [
                {
                    "property_type": "multi_family",
                    "city_or_postal": "40545 Düsseldorf",
                    "units_count": 8,
                    "monthly_rental_income": "9850.00",
                    "tenancy_status": "long_term_tenants",
                    "owner_name": "Johannes van den Berg",
                    "owner_email": "j.vandenberg@example.nl",
                    "owner_phone": "+31 6 42891034",
                    "preferred_contact": "phone",
                    "preferred_language": "nl",
                    "notes": "Altbau uit 1914, volledig verhuurd. Discreet verkooptraject gewenst.",
                    "privacy_accepted": True,
                    "status": "new",
                },
                {
                    "property_type": "apartment",
                    "city_or_postal": "20255 Hamburg",
                    "units_count": 2,
                    "monthly_rental_income": "2480.00",
                    "tenancy_status": "fully_rented",
                    "owner_name": "Dr. Katrin Hoffmann",
                    "owner_email": "k.hoffmann@example.de",
                    "owner_phone": "+49 40 7812340",
                    "preferred_contact": "email",
                    "preferred_language": "en",
                    "notes": "Two adjacent rented apartments in Eimsbüttel, retiring next year.",
                    "privacy_accepted": True,
                    "status": "contacted",
                },
                {
                    "property_type": "mixed_use",
                    "city_or_postal": "50674 Köln",
                    "units_count": 11,
                    "monthly_rental_income": "14200.00",
                    "tenancy_status": "mixed",
                    "owner_name": "Bram & Sanne Verhoeven",
                    "owner_email": "verhoeven.holding@example.nl",
                    "owner_phone": "+31 20 7941200",
                    "preferred_contact": "whatsapp",
                    "preferred_language": "nl",
                    "notes": "9 woningen + 2 kleine winkelruimtes. Voorkeur voor overdracht Q3.",
                    "privacy_accepted": True,
                    "status": "offer_sent",
                },
            ]
            for item in sample_inquiries:
                PropertyInquiry.objects.create(**item)

        if CallbackRequest.objects.count() == 0:
            sample_callbacks = [
                {
                    "owner_name": "Martijn Kooijman",
                    "phone": "+31 6 51203344",
                    "city": "Essen",
                    "preferred_time": "morning",
                    "preferred_language": "nl",
                    "privacy_accepted": True,
                    "status": "new",
                },
                {
                    "owner_name": "Stefan Richter",
                    "phone": "+49 89 4120987",
                    "city": "München",
                    "preferred_time": "afternoon",
                    "preferred_language": "en",
                    "privacy_accepted": True,
                    "status": "called",
                },
            ]
            for cb in sample_callbacks:
                CallbackRequest.objects.create(**cb)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {AcquiredProperty.objects.count()} acquisitions, "
                f"{Testimonial.objects.count()} testimonials, "
                f"{FAQItem.objects.count()} FAQs, "
                f"{PropertyInquiry.objects.count()} inquiries, and "
                f"{CallbackRequest.objects.count()} callbacks."
            )
        )

