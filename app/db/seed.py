from sqlalchemy import delete, func, select

from app.db.database import SessionLocal
from app.models import CaseCard, CaseFeature, Image, Partner, Section, SocialNetwork, StatCard


SECTIONS = [
    {
        "key": "hero",
        "tag": "IT outsourcing company",
        "heading": "Technologies that work for your business",
        "description": (
            "MonteGroup develops AI agents, automates business processes, "
            "and delivers turnkey digital products."
        ),
    },
    {
        "key": "about",
        "tag": "About us",
        "heading": "We build technologies that solve real-world challenges",
        "description": (
            "MonteGroup is an IT outsourcing company delivering turnkey technology solutions. "
            "We help businesses grow faster with artificial intelligence and automation."
        ),
    },
    {
        "key": "projects",
        "tag": "Our projects",
        "heading": "Cases we have delivered",
        "description": (
            "Each project solves a real business challenge. Here is what we have already launched."
        ),
    },
    {
        "key": "partners",
        "tag": "Trusted by",
        "heading": "Companies we work with",
        "description": "A selection of organizations and products we support with development and automation.",
    },
    {
        "key": "team",
        "tag": "Team",
        "heading": "People behind MonteGroup",
        "description": (
            "We are 10+ specialists: developers, designers, analysts, and project managers. "
            "We operate as one mechanism and take full ownership of the product lifecycle."
        ),
    },
    {
        "key": "contact",
        "tag": "Contact",
        "heading": "Ready to discuss your project?",
        "description": "Write to us, and we will reply within 24 hours with a solution tailored to your task.",
    },
]

IMAGES = [
    {"key": "hero_illustration", "link": "/static/assets/hero-illustration.svg"},
    {"key": "about_illustration", "link": "/static/assets/about-illustration.svg"},
    {"key": "team_photo", "link": "/static/assets/team-illustration.svg"},
    {"key": "world_map", "link": "/static/assets/world-map.svg"},
    {"key": "case_sdu", "link": "/static/assets/case-sdu.svg"},
    {"key": "case_sheber", "link": "/static/assets/case-sheber.svg"},
    {"key": "case_hickmet", "link": "/static/assets/case-hickmet.svg"},
    {"key": "case_certification", "link": "/static/assets/case-certification.svg"},
    {"key": "case_visa", "link": "/static/assets/case-visa.svg"},
]

STAT_CARDS = [
    {
        "number": "7845+",
        "description": "APPROVED VISAS",
        "logo_url": "/static/assets/case-visa.svg",
        "logo_alt": "Visa processing",
        "sort_order": 1,
        "is_active": True,
    },
    {
        "number": "8 800",
        "description": "STUDENTS ON LIFE.SDU.EDU.KZ PLATFORM",
        "logo_url": "/static/assets/case-sdu.svg",
        "logo_alt": "SDU platform",
        "sort_order": 2,
        "is_active": True,
    },
    {
        "number": "148 000+",
        "description": "TESTS COMPLETED IN @SHEBEREDU_BOT",
        "logo_url": "/static/assets/case-certification.svg",
        "logo_alt": "Certification bot",
        "sort_order": 3,
        "is_active": True,
    },
    {
        "number": "100 000+",
        "description": "VISITS PER SEASON ON SHEBER.EDUCATION",
        "logo_url": "/static/assets/case-sheber.svg",
        "logo_alt": "Sheber Education",
        "sort_order": 4,
        "is_active": True,
    },
]

CASE_CARDS = [
    {
        "image_url": "/static/assets/case-sdu.svg",
        "project_type": "Platform",
        "logo_url": "/static/assets/case-sdu.svg",
        "logo_alt": "SDU Life App",
        "heading": "SDU Life App",
        "description": "Campus social platform for SDU students. Helps track student life, join events, and manage bookings.",
        "link_text": "sdu.edu.kz",
        "link_url": "https://sdu.edu.kz",
        "sort_order": 1,
        "is_active": True,
        "features": ["8,432 users", "AI analytics", "Booking management", "CRM system"],
    },
    {
        "image_url": "/static/assets/case-sheber.svg",
        "project_type": "Web",
        "logo_url": "/static/assets/case-sheber.svg",
        "logo_alt": "Sheber Education",
        "heading": "Sheber Education",
        "description": "Educational platform for UNT preparation. Courses, tests, and video lessons in one place. Over 100,000 visits per academic season.",
        "link_text": "sheber.education",
        "link_url": "https://sheber.education",
        "sort_order": 2,
        "is_active": True,
        "features": ["25,000 users monthly", "7 tools", "6,000 users", "100,000 learning materials"],
    },
    {
        "image_url": "/static/assets/case-hickmet.svg",
        "project_type": "Web",
        "logo_url": "/static/assets/case-hickmet.svg",
        "logo_alt": "Transfer Hickmet",
        "heading": "Transfer Hickmet",
        "description": "Web platform for transfer and logistics. Full-cycle delivery from architecture to launch and support.",
        "link_text": "hickmet",
        "link_url": "https://hickmet.com",
        "sort_order": 3,
        "is_active": True,
        "features": ["Architecture", "Launch support", "Process management"],
    },
    {
        "image_url": "/static/assets/case-certification.svg",
        "project_type": "AI Bot",
        "logo_url": "/static/assets/case-certification.svg",
        "logo_alt": "Certification Bot",
        "heading": "Certification Bot",
        "description": "Telegram bot for certification preparation with daily tests, progress analytics, and mistake review.",
        "link_text": "sheber.education",
        "link_url": "https://sheber.education",
        "sort_order": 4,
        "is_active": True,
        "features": ["148,000 completed tests", "19,000 users", "40,000,000 KZT revenue in 10 months"],
    },
    {
        "image_url": "/static/assets/case-visa.svg",
        "project_type": "Automation",
        "logo_url": "/static/assets/case-visa.svg",
        "logo_alt": "Visa Processing Service",
        "heading": "Visa Processing Service",
        "description": "Automated visa application processing platform. Processing time reduced dramatically to up to 200 applications per day without manual work.",
        "link_text": "hickmet",
        "link_url": "https://hickmet.com",
        "sort_order": 5,
        "is_active": True,
        "features": ["90% time savings", "Accuracy 99.98%", "Speed 10x faster", "200 applications per day"],
    },
]

PARTNERS = [
    {"text": "SDU University", "sort_order": 1, "is_active": True},
    {"text": "Sheber Education", "sort_order": 2, "is_active": True},
    {"text": "Hickmet", "sort_order": 3, "is_active": True},
    {"text": "JUZ40", "sort_order": 4, "is_active": True},
]

SOCIAL_NETWORKS = [
    {
        "platform": "instagram",
        "label": "Instagram",
        "url": "https://instagram.com/montegroup",
        "sort_order": 1,
        "is_active": True,
    },
    {
        "platform": "linkedin",
        "label": "LinkedIn",
        "url": "https://linkedin.com/company/montegroup",
        "sort_order": 2,
        "is_active": True,
    },
    {
        "platform": "telegram",
        "label": "Telegram",
        "url": "https://t.me/montegroup",
        "sort_order": 3,
        "is_active": True,
    },
]


async def seed() -> None:
    async with SessionLocal() as session:
        for model in (CaseFeature, CaseCard, StatCard, Partner, SocialNetwork, Section, Image):
            await session.execute(delete(model))
        await session.commit()

        session.add_all([Section(**item) for item in SECTIONS])
        session.add_all([Image(**item) for item in IMAGES])
        session.add_all([StatCard(**item) for item in STAT_CARDS])
        session.add_all([Partner(**item) for item in PARTNERS])
        session.add_all([SocialNetwork(**item) for item in SOCIAL_NETWORKS])
        await session.flush()

        for case_data in CASE_CARDS:
            features = case_data.pop("features")
            case = CaseCard(**case_data)
            session.add(case)
            await session.flush()
            session.add_all(
                [
                    CaseFeature(case_id=case.id, text=feature, sort_order=index)
                    for index, feature in enumerate(features, start=1)
                ]
            )

        await session.commit()

        sections_count = await session.scalar(select(func.count()).select_from(Section))
        print(f"Seeded landing data. Sections: {sections_count}")


if __name__ == "__main__":
    import asyncio

    asyncio.run(seed())
