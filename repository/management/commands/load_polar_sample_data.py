from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from repository.models import Category, ResearchPaper
from education.models import EducationalResource
from media_library.models import MediaItem
from outreach.models import OutreachEvent


class Command(BaseCommand):
    help = "Populate database with realistic polar science sample data and configure roles/groups"

    def handle(self, *args, **options):
        self.stdout.write("Configuring groups and permissions...")

        # Create Contributor group
        contributor_group, created = Group.objects.get_or_create(name='Contributor')
        paper_ct = ContentType.objects.get_for_model(ResearchPaper)
        edu_ct = ContentType.objects.get_for_model(EducationalResource)
        event_ct = ContentType.objects.get_for_model(OutreachEvent)

        add_paper = Permission.objects.get(content_type=paper_ct, codename='add_researchpaper')
        add_edu = Permission.objects.get(content_type=edu_ct, codename='add_educationalresource')
        add_event = Permission.objects.get(content_type=event_ct, codename='add_outreachevent')

        contributor_group.permissions.set([add_paper, add_edu, add_event])

        # Create Editorial group (can publish/change)
        editorial_group, _ = Group.objects.get_or_create(name='Editor')
        change_paper = Permission.objects.get(content_type=paper_ct, codename='change_researchpaper')
        change_edu = Permission.objects.get(content_type=edu_ct, codename='change_educationalresource')
        change_event = Permission.objects.get(content_type=event_ct, codename='change_outreachevent')
        editorial_group.permissions.set([add_paper, add_edu, add_event, change_paper, change_edu, change_event])

        self.stdout.write("Populating shared categories...")
        cat_glacier, _ = Category.objects.get_or_create(
            name="Glaciology & Ice Sheets",
            defaults={"description": "Study of glaciers, ice caps, continental ice sheets, and sea ice dynamics."}
        )
        cat_climate, _ = Category.objects.get_or_create(
            name="Polar Climatology",
            defaults={"description": "Atmospheric systems, polar vortex analysis, and polar amplification phenomena."}
        )
        cat_bio, _ = Category.objects.get_or_create(
            name="Polar Marine Ecology & Biodiversity",
            defaults={"description": "Benthic flora, krill swarms, polar bears, penguins, and cold-adapted microbial life."}
        )
        cat_ocean, _ = Category.objects.get_or_create(
            name="Southern Ocean & Arctic Oceanography",
            defaults={"description": "Thermohaline circulation, polar deep water masses, and ocean acidification."}
        )

        self.stdout.write("Creating research papers...")
        ResearchPaper.objects.get_or_create(
            title="Rapid Thinning and Basal Melt of the Thwaites Glacier Ice Shelf",
            defaults={
                "abstract": "This study analyzes radar sounding and sub-ice oceanographic measurements documenting unprecedented basal melting along the grounding line of Thwaites Glacier, West Antarctica.",
                "author": "Dr. Sarah Lindqvist & Polar Glaciology Consortium",
                "category": cat_glacier,
                "publication_date": date(2025, 4, 15),
                "keywords": "Thwaites Glacier, West Antarctica, basal melt, ice dynamics, sea level rise",
                "source_url": "https://doi.org/10.1038/s41558-polar-glaciology-001",
                "status": ResearchPaper.Status.PUBLISHED
            }
        )

        ResearchPaper.objects.get_or_create(
            title="Arctic Polar Amplification and Winter Midlatitude Weather Extremes",
            defaults={
                "abstract": "We evaluate the weakening circum-Arctic jet stream and persistent planetary wave patterns linked to reduced Arctic sea-ice extent and upper-tropospheric temperature gradients.",
                "author": "Prof. Alexei Morozov",
                "category": cat_climate,
                "publication_date": date(2025, 8, 22),
                "keywords": "polar amplification, Arctic sea ice, jet stream, climate variability",
                "source_url": "https://doi.org/10.1175/JCLI-polar-amplification-2025",
                "status": ResearchPaper.Status.PUBLISHED
            }
        )

        ResearchPaper.objects.get_or_create(
            title="Antarctic Krill (Euphausia superba) Demographic Responses to Warming Waters",
            defaults={
                "abstract": "Field surveys along the Western Antarctic Peninsula indicate southward habitat compression of Euphausia superba in response to diminishing winter sea ice pack duration.",
                "author": "Dr. Elena Rossi & Southern Ocean Marine Taskforce",
                "category": cat_bio,
                "publication_date": date(2025, 11, 5),
                "keywords": "Euphausia superba, Antarctic krill, trophic web, Western Antarctic Peninsula",
                "source_url": "https://doi.org/10.3354/meps-polar-krill-025",
                "status": ResearchPaper.Status.PUBLISHED
            }
        )

        ResearchPaper.objects.get_or_create(
            title="Microbial Extremophiles in Subglacial Lake Vostok Ice Cores (Draft)",
            defaults={
                "abstract": "Preliminary metagenomic sequencing from accretion ice above Lake Vostok revealing viable chemosynthetic bacterial lineages.",
                "author": "Dr. Mikhail Petrov",
                "category": cat_bio,
                "publication_date": date(2026, 1, 10),
                "keywords": "Lake Vostok, extremophiles, astrobiology, subglacial",
                "status": ResearchPaper.Status.DRAFT
            }
        )

        self.stdout.write("Creating educational resources...")
        EducationalResource.objects.get_or_create(
            title="Understanding Polar Albedo: Why Ice Matters to Earth's Thermostat",
            defaults={
                "content": "The polar albedo effect is a critical climate feedback mechanism. White sea ice reflects up to 85% of solar radiation back into space. As warming temperatures melt sea ice, dark ocean water is exposed, which absorbs 90% of incident radiation instead of reflecting it. This creates a self-reinforcing warming cycle known as the ice-albedo feedback.",
                "category": cat_climate,
                "resource_type": EducationalResource.ResourceType.ARTICLE,
                "difficulty_level": EducationalResource.DifficultyLevel.BEGINNER,
                "author": "Polar Science Education Network",
                "status": EducationalResource.Status.PUBLISHED
            }
        )

        EducationalResource.objects.get_or_create(
            title="Field Guide to Antarctic Wildlife Adaptations",
            defaults={
                "content": "How do organisms survive in sub-zero polar temperatures? This guide covers antifreeze glycoproteins in Notothenioid fish, emperor penguin feather microstructures, blubber heat retention in Weddell seals, and cryptobiotic mosses that survive total desiccation through polar winters.",
                "category": cat_bio,
                "resource_type": EducationalResource.ResourceType.GUIDE,
                "difficulty_level": EducationalResource.DifficultyLevel.INTERMEDIATE,
                "author": "Dr. Miriam O'Connor",
                "status": EducationalResource.Status.PUBLISHED
            }
        )

        EducationalResource.objects.get_or_create(
            title="University Lab Curriculum: Numerical Ice Sheet Flow Modeling",
            defaults={
                "content": "A step-by-step laboratory module implementing the Shallow Ice Approximation (SIA) equations using Python and finite difference methods for calculating ice flow velocities.",
                "category": cat_glacier,
                "resource_type": EducationalResource.ResourceType.CURRICULUM,
                "difficulty_level": EducationalResource.DifficultyLevel.ADVANCED,
                "author": "Prof. David Vance",
                "status": EducationalResource.Status.PUBLISHED
            }
        )

        self.stdout.write("Creating media items...")
        MediaItem.objects.get_or_create(
            title="Calving Event at Helheim Glacier, East Greenland",
            defaults={
                "description": "High-resolution time-lapse video documenting a multi-gigaton iceberg calving front detachment captured by autonomous polar monitoring cameras.",
                "media_type": MediaItem.MediaType.VIDEO,
                "media_url": "https://www.youtube.com/watch?v=sample-polar-helheim",
                "category": cat_glacier,
                "source": "Arctic Environmental Monitoring Agency",
                "status": MediaItem.Status.PUBLISHED
            }
        )

        MediaItem.objects.get_or_create(
            title="Deep Oceanic Under-Ice Survey in the Ross Sea",
            defaults={
                "description": "Submersible camera footage highlighting glass sponge ecosystems and giant Antarctic isopods underneath 300 meters of Ross Ice Shelf.",
                "media_type": MediaItem.MediaType.DOCUMENTARY,
                "media_url": "https://vimeo.com/sample-antarctic-deepsea",
                "category": cat_ocean,
                "source": "Southern Ocean ROV Expedition",
                "status": MediaItem.Status.PUBLISHED
            }
        )

        MediaItem.objects.get_or_create(
            title="Aurora Australis over Amundsen-Scott South Pole Station",
            defaults={
                "description": "Spectacular photographic capture of the southern lights intersecting the polar research facility during the austral winter.",
                "media_type": MediaItem.MediaType.IMAGE,
                "media_url": "https://images.nasa.gov/sample-aurora-australis.jpg",
                "category": cat_climate,
                "source": "NASA Polar Earth Observatory",
                "status": MediaItem.Status.PUBLISHED
            }
        )

        self.stdout.write("Creating outreach events...")
        now = timezone.now()
        OutreachEvent.objects.get_or_create(
            title="International Polar Science Youth Summit 2026",
            defaults={
                "description": "A global interactive webinar connecting high school and undergraduate researchers directly with climate scientists stationed at McMurdo and Svalbard research bases.",
                "event_type": OutreachEvent.EventType.WEBINAR,
                "event_date": now + timedelta(days=14),
                "location": "Online via Zoom / Polar Education Stream",
                "organizer": "Global Polar Outreach Taskforce",
                "registration_url": "https://polar-summit2026.example.org/register",
                "status": OutreachEvent.Status.PUBLISHED
            }
        )

        OutreachEvent.objects.get_or_create(
            title="Hands-on Workshop: Glaciological Remote Sensing & Satellite Imagery",
            defaults={
                "description": "Training workshop using open-source synthetic aperture radar (SAR) and optical satellite data to map ice shelf velocities.",
                "event_type": OutreachEvent.EventType.WORKSHOP,
                "event_date": now + timedelta(days=30),
                "location": "National Polar Science Auditorium & Livestream",
                "organizer": "Institute for Antarctic & Cryospheric Research",
                "registration_url": "https://polar-portal.example.org/workshop-sar",
                "status": OutreachEvent.Status.PUBLISHED
            }
        )

        OutreachEvent.objects.get_or_create(
            title="Public Exhibition: The Frozen Frontier - 100 Years of Polar Expeditions",
            defaults={
                "description": "Historical artifacts, modern scientific gear, and sensory climate chambers demonstrating polar survival and research milestones.",
                "event_type": OutreachEvent.EventType.EXHIBITION,
                "event_date": now + timedelta(days=45),
                "location": "Science City Central Gallery",
                "organizer": "Polar Heritage Society",
                "status": OutreachEvent.Status.PUBLISHED
            }
        )

        self.stdout.write(self.style.SUCCESS("Successfully loaded realistic polar science sample data and initialized user roles!"))
