import sys
from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.models import *
from app.core.security import get_password_hash
from app.core.enums import UserRole, OrganizationType, ProposalStatus
from datetime import datetime, timedelta


def seed_database():
    # Create tables
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # Check if data already exists
        if db.query(User).count() > 0:
            print("Database already has data. Skipping seed.")
            return

        print("Starting database seed...")

        # Create Organizations
        print("Creating organizations...")
        org_mof = Organization(
            name="Ministry of Finance",
            name_ar="وزارة المالية",
            type=OrganizationType.GOVERNMENT,
            sector="Finance"
        )
        org_moh = Organization(
            name="Ministry of Health",
            name_ar="وزارة الصحة",
            type=OrganizationType.GOVERNMENT,
            sector="Health"
        )
        org_moe = Organization(
            name="Ministry of Education",
            name_ar="وزارة التعليم",
            type=OrganizationType.GOVERNMENT,
            sector="Education"
        )
        org_techcorp = Organization(
            name="TechCorp Solutions",
            name_ar="شركة تيك كورب للحلول",
            type=OrganizationType.SERVICE_PROVIDER,
            sector="Technology"
        )
        org_innovate = Organization(
            name="Innovate SA",
            name_ar="شركة إنوفيت السعودية",
            type=OrganizationType.SERVICE_PROVIDER,
            sector="Innovation"
        )
        org_aicompany = Organization(
            name="AI Company",
            name_ar="شركة الذكاء الاصطناعي",
            type=OrganizationType.SERVICE_PROVIDER,
            sector="Artificial Intelligence"
        )

        db.add_all([org_mof, org_moh, org_moe, org_techcorp, org_innovate, org_aicompany])
        db.commit()

        # Create Users
        print("Creating users...")
        password = "password123"
        hashed_password = get_password_hash(password)

        # Government users
        user_gov1 = User(
            email="gov1@mof.gov.sa",
            password_hash=hashed_password,
            full_name="Ahmed Al-Mansour",
            role=UserRole.END_USER,
            organization_id=org_mof.id,
            national_id="1234567890"
        )
        user_gov2 = User(
            email="gov2@moh.gov.sa",
            password_hash=hashed_password,
            full_name="Fatima Al-Zahrani",
            role=UserRole.END_USER,
            organization_id=org_moh.id,
            national_id="1234567891"
        )
        user_gov3 = User(
            email="gov3@moe.gov.sa",
            password_hash=hashed_password,
            full_name="Mohammed Al-Qarni",
            role=UserRole.END_USER,
            organization_id=org_moe.id,
            national_id="1234567892"
        )

        # SDAIA reviewers
        user_reviewer1 = User(
            email="reviewer1@sdaia.gov.sa",
            password_hash=hashed_password,
            full_name="Dr. Sarah Al-Ghamdi",
            role=UserRole.SDAIA_REVIEWER,
            organization_id=None,
            national_id="1234567893"
        )
        user_reviewer2 = User(
            email="reviewer2@sdaia.gov.sa",
            password_hash=hashed_password,
            full_name="Dr. Khalid Al-Otaibi",
            role=UserRole.SDAIA_REVIEWER,
            organization_id=None,
            national_id="1234567894"
        )

        # Service providers
        user_provider1 = User(
            email="provider1@techcorp.com",
            password_hash=hashed_password,
            full_name="John Smith",
            role=UserRole.SERVICE_PROVIDER,
            organization_id=org_techcorp.id,
            national_id="1234567895"
        )
        user_provider2 = User(
            email="provider2@innovate.sa",
            password_hash=hashed_password,
            full_name="Nora Al-Harbi",
            role=UserRole.SERVICE_PROVIDER,
            organization_id=org_innovate.id,
            national_id="1234567896"
        )
        user_provider3 = User(
            email="provider3@aicompany.com",
            password_hash=hashed_password,
            full_name="Ali Al-Shammari",
            role=UserRole.SERVICE_PROVIDER,
            organization_id=org_aicompany.id,
            national_id="1234567897"
        )

        db.add_all([
            user_gov1, user_gov2, user_gov3,
            user_reviewer1, user_reviewer2,
            user_provider1, user_provider2, user_provider3
        ])
        db.commit()

        # Create Proposals with various statuses
        print("Creating proposals...")

        # Draft proposals
        proposal1 = Proposal(
            title="Digital Health Records System",
            description="A comprehensive system to digitize and manage patient health records across all healthcare facilities",
            objectives="Improve patient care quality, reduce medical errors, enable data-driven healthcare decisions",
            scope="National healthcare facilities, integration with existing systems, mobile access for doctors",
            requirements="Cloud infrastructure, mobile applications, integration APIs, security compliance",
            preferred_handler="Service Provider",
            status=ProposalStatus.DRAFT,
            submitted_by=user_gov2.id,
            organization_id=org_moh.id,
            created_at=datetime.utcnow() - timedelta(days=5)
        )

        proposal2 = Proposal(
            title="Smart Traffic Management System",
            description="AI-powered traffic management to reduce congestion in major cities",
            objectives="Reduce traffic congestion by 30%, improve commute times, reduce carbon emissions",
            scope="Major cities, integration with traffic cameras and sensors, real-time monitoring",
            requirements="AI/ML capabilities, IoT integration, real-time data processing",
            preferred_handler="SDAIA",
            status=ProposalStatus.DRAFT,
            submitted_by=user_gov1.id,
            organization_id=org_mof.id,
            created_at=datetime.utcnow() - timedelta(days=3)
        )

        # Submitted proposal
        proposal3 = Proposal(
            title="Student Performance Analytics Platform",
            description="Data analytics platform to track and improve student performance across educational institutions",
            objectives="Identify at-risk students early, personalize learning paths, improve graduation rates",
            scope="K-12 and higher education institutions, teacher and parent portals, predictive analytics",
            requirements="Data analytics engine, dashboard visualization, predictive modeling",
            preferred_handler="Service Provider",
            status=ProposalStatus.SUBMITTED,
            submitted_by=user_gov3.id,
            organization_id=org_moe.id,
            created_at=datetime.utcnow() - timedelta(days=7),
            submitted_at=datetime.utcnow() - timedelta(days=6)
        )

        # Under review
        proposal4 = Proposal(
            title="Budget Forecasting AI System",
            description="Machine learning system to improve budget forecasting accuracy for government entities",
            objectives="Increase forecasting accuracy, optimize resource allocation, reduce budget overruns",
            scope="All government entities, historical data analysis, scenario planning tools",
            requirements="ML models, historical financial data integration, reporting tools",
            preferred_handler="SDAIA",
            status=ProposalStatus.UNDER_REVIEW,
            submitted_by=user_gov1.id,
            organization_id=org_mof.id,
            created_at=datetime.utcnow() - timedelta(days=10),
            submitted_at=datetime.utcnow() - timedelta(days=9)
        )

        # Assigned to SDAIA
        proposal5 = Proposal(
            title="Data Governance Framework Implementation",
            description="Comprehensive framework for data governance and compliance across government",
            objectives="Standardize data practices, ensure compliance, improve data quality",
            scope="Government-wide implementation, policy development, training programs",
            requirements="Framework documentation, training materials, compliance tools",
            preferred_handler="SDAIA",
            status=ProposalStatus.ASSIGNED_TO_SDAIA,
            submitted_by=user_gov2.id,
            organization_id=org_moh.id,
            assigned_to=user_reviewer1.id,
            created_at=datetime.utcnow() - timedelta(days=15),
            submitted_at=datetime.utcnow() - timedelta(days=14)
        )

        # Sent to providers
        proposal6 = Proposal(
            title="Citizen Services Chatbot",
            description="AI-powered chatbot to handle citizen inquiries and service requests 24/7",
            objectives="Improve citizen satisfaction, reduce call center load, provide 24/7 service",
            scope="Multi-channel deployment (web, mobile, social media), Arabic and English support",
            requirements="NLP capabilities, Arabic language support, integration with service systems",
            preferred_handler="Service Provider",
            status=ProposalStatus.SENT_TO_PROVIDERS,
            submitted_by=user_gov3.id,
            organization_id=org_moe.id,
            created_at=datetime.utcnow() - timedelta(days=20),
            submitted_at=datetime.utcnow() - timedelta(days=19)
        )

        # Awarded
        proposal7 = Proposal(
            title="Tax Compliance Prediction System",
            description="Predictive analytics system to identify potential tax compliance issues",
            objectives="Improve tax collection rates, reduce evasion, optimize audit resources",
            scope="All taxpayers, risk scoring, automated alerts, audit recommendations",
            requirements="ML models, taxpayer data integration, risk assessment algorithms",
            preferred_handler="Service Provider",
            status=ProposalStatus.AWARDED,
            submitted_by=user_gov1.id,
            organization_id=org_mof.id,
            created_at=datetime.utcnow() - timedelta(days=30),
            submitted_at=datetime.utcnow() - timedelta(days=29)
        )

        # Closed
        proposal8 = Proposal(
            title="Healthcare Resource Optimization",
            description="Optimization system for healthcare resource allocation and scheduling",
            objectives="Reduce wait times, optimize resource utilization, improve patient flow",
            scope="Hospital operations, staff scheduling, equipment management",
            requirements="Optimization algorithms, real-time tracking, scheduling tools",
            preferred_handler="SDAIA",
            status=ProposalStatus.CLOSED,
            submitted_by=user_gov2.id,
            organization_id=org_moh.id,
            assigned_to=user_reviewer2.id,
            created_at=datetime.utcnow() - timedelta(days=45),
            submitted_at=datetime.utcnow() - timedelta(days=44)
        )

        db.add_all([proposal1, proposal2, proposal3, proposal4, proposal5, proposal6, proposal7, proposal8])
        db.commit()

        # Create reviews for reviewed proposals
        print("Creating reviews...")
        review1 = Review(
            proposal_id=proposal5.id,
            reviewer_id=user_reviewer1.id,
            strategic_alignment="Highly aligned with national data strategy",
            feasibility="Feasible with SDAIA internal resources",
            innovation_level="Moderate - leverages best practices",
            notes="Strong proposal, recommend internal handling",
            routing_decision="SDAIA_INTERNAL"
        )

        review2 = Review(
            proposal_id=proposal6.id,
            reviewer_id=user_reviewer2.id,
            strategic_alignment="Aligned with digital transformation goals",
            feasibility="Requires specialized NLP expertise",
            innovation_level="High - Arabic NLP is complex",
            notes="Recommend engaging specialized providers",
            routing_decision="SERVICE_PROVIDERS",
            selected_providers=f"{user_provider1.id},{user_provider2.id},{user_provider3.id}"
        )

        db.add_all([review1, review2])
        db.commit()

        # Create provider proposals for proposal6
        print("Creating provider proposals...")
        pp1 = ProviderProposal(
            proposal_id=proposal6.id,
            provider_id=user_provider1.id,
            technical_approach="We will use state-of-the-art transformer models fine-tuned for Arabic language. Our solution includes GPT-based NLP, integration with multiple channels (web, mobile, WhatsApp), and comprehensive analytics dashboard.",
            cost_estimate=450000.00,
            timeline_estimate="6 months development + 2 months deployment",
            additional_notes="We have experience with 5+ government chatbot projects in the region"
        )

        pp2 = ProviderProposal(
            proposal_id=proposal6.id,
            provider_id=user_provider2.id,
            technical_approach="Our approach leverages hybrid AI combining rule-based and ML models optimized for government services. We offer cloud-native deployment, 99.9% uptime SLA, and continuous learning from interactions.",
            cost_estimate=380000.00,
            timeline_estimate="5 months end-to-end including training",
            additional_notes="ISO 27001 certified, local data hosting available"
        )

        pp3 = ProviderProposal(
            proposal_id=proposal7.id,
            provider_id=user_provider2.id,
            technical_approach="Advanced ML models for risk scoring, real-time taxpayer behavior analysis, automated audit prioritization, integration with existing tax systems.",
            cost_estimate=520000.00,
            timeline_estimate="8 months including model training and validation"
        )

        db.add_all([pp1, pp2, pp3])
        db.commit()

        # Update proposal6 status
        proposal6.status = ProposalStatus.PROPOSALS_RECEIVED
        db.commit()

        # Create award for proposal7
        print("Creating awards...")
        award1 = Award(
            proposal_id=proposal7.id,
            provider_proposal_id=pp3.id,
            award_notes="Selected based on superior technical approach and proven track record in financial systems"
        )

        db.add(award1)
        db.commit()

        print("✅ Database seeded successfully!")
        print("\n=== Login Credentials ===")
        print("Password for all users: password123")
        print("\nGovernment Users:")
        print("  - gov1@mof.gov.sa (Ministry of Finance)")
        print("  - gov2@moh.gov.sa (Ministry of Health)")
        print("  - gov3@moe.gov.sa (Ministry of Education)")
        print("\nSDAIA Reviewers:")
        print("  - reviewer1@sdaia.gov.sa")
        print("  - reviewer2@sdaia.gov.sa")
        print("\nService Providers:")
        print("  - provider1@techcorp.com")
        print("  - provider2@innovate.sa")
        print("  - provider3@aicompany.com")

    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
