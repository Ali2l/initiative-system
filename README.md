# National Innovation & Initiative Submission Platform (MVP)

A centralized platform for government entities to submit innovation initiatives, with SDAIA as the central assessor routing proposals to internal teams or service providers.

## Tech Stack

**Backend:**
- FastAPI (Python 3.11+)
- PostgreSQL 15
- SQLAlchemy ORM
- JWT Authentication

**Frontend:**
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS

## Project Structure

```
initiative_system/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/     # API endpoints
│   │   ├── core/    # Config, security, database
│   │   ├── models/  # SQLAlchemy models
│   │   └── schemas/ # Pydantic schemas
│   ├── alembic/     # Database migrations
│   └── seed_data.py # Demo data
├── frontend/         # Next.js frontend
└── docker-compose.yml
```

## Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose

### Backend Setup

1. **Start PostgreSQL**
   ```bash
   docker-compose up -d
   ```

2. **Create Python virtual environment**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database & run migrations**
   ```bash
   alembic upgrade head
   ```

5. **Seed demo data**
   ```bash
   python seed_data.py
   ```

6. **Run backend server**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

   Backend API: http://localhost:8000
   API Docs: http://localhost:8000/docs

### Frontend Setup

1. **Install dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Run development server**
   ```bash
   npm run dev
   ```

   Frontend: http://localhost:3000

## Demo Users

All users have password: `password123`

**Government Users (END_USER):**
- gov1@mof.gov.sa - Ministry of Finance
- gov2@moh.gov.sa - Ministry of Health
- gov3@moe.gov.sa - Ministry of Education

**SDAIA Reviewers:**
- reviewer1@sdaia.gov.sa
- reviewer2@sdaia.gov.sa

**Service Providers:**
- provider1@techcorp.com - TechCorp Solutions
- provider2@innovate.sa - Innovate SA
- provider3@aicompany.com - AI Company

## User Workflows

### End User (Government Entity)
1. Login with government account
2. View dashboard with my proposals
3. Create new proposal (draft)
4. Edit and upload files
5. Submit proposal
6. Track proposal status
7. View awarded provider

### SDAIA Reviewer
1. Login with reviewer account
2. View review queue (submitted proposals)
3. Review proposal details
4. Create assessment with routing decision:
   - Route to SDAIA internal → Mark complete when done
   - Route to Service Providers → Select providers
5. View provider proposals
6. Award winner
7. Close completed proposals

### Service Provider
1. Login with provider account
2. View opportunities (proposals sent to providers)
3. View proposal details
4. Submit proposal with technical approach and cost
5. View award status

## API Endpoints

### Authentication
- `POST /api/v1/auth/login` - Login
- `GET /api/v1/auth/me` - Get current user

### Proposals
- `GET /api/v1/proposals/` - List proposals
- `GET /api/v1/proposals/{id}` - Get proposal details
- `POST /api/v1/proposals/` - Create proposal
- `PUT /api/v1/proposals/{id}` - Update proposal
- `POST /api/v1/proposals/{id}/submit` - Submit proposal
- `DELETE /api/v1/proposals/{id}` - Delete draft

### Reviews
- `POST /api/v1/reviews/` - Create review & route
- `GET /api/v1/reviews/proposal/{id}` - Get reviews
- `POST /api/v1/reviews/{id}/complete` - Mark SDAIA proposal complete

### Provider Proposals
- `POST /api/v1/provider-proposals/` - Submit proposal
- `GET /api/v1/provider-proposals/my-proposals` - My submissions
- `GET /api/v1/provider-proposals/proposal/{id}` - Get all bids (SDAIA only)

### Awards
- `POST /api/v1/awards/` - Create award
- `GET /api/v1/awards/{proposal_id}` - Get award details
- `POST /api/v1/awards/{proposal_id}/close` - Close awarded proposal

### File Uploads
- `POST /api/v1/uploads/proposals/{id}/files` - Upload files
- `GET /api/v1/uploads/files/{id}` - Download file
- `DELETE /api/v1/uploads/files/{id}` - Delete file

## Workflow States

```
DRAFT → SUBMITTED → UNDER_REVIEW
  ├→ ASSIGNED_TO_SDAIA → CLOSED
  └→ SENT_TO_PROVIDERS → PROPOSALS_RECEIVED → AWARDED → CLOSED
```

## Development Notes

- Backend runs on port 8000
- Frontend runs on port 3000
- PostgreSQL on port 5432
- All passwords in seed data: `password123`
- File uploads stored in `backend/uploads/`
- Max file size: 10MB
- Allowed file types: PDF, DOCX, XLSX, PPTX, images

## Next Steps (Post-MVP)

- [ ] Email notifications
- [ ] Real-time updates (WebSockets)
- [ ] Advanced analytics dashboard
- [ ] Academic institution workflow
- [ ] Rejection & rerouting flows
- [ ] Clarification requests
- [ ] Contract management
- [ ] Audit trail
- [ ] Arabic language support (i18n)
- [ ] Production deployment
