# AI Resume & Job Matching Platform

A production-style starter project implementing resume analysis, ATS scoring, skill extraction, job matching, skill-gap recommendations, applications, JWT authentication, PostgreSQL persistence, MongoDB-ready architecture, Docker and AWS deployment structure.

## Stack
- Frontend: Next.js, TypeScript, React
- Backend: FastAPI, Python
- Databases: PostgreSQL + MongoDB-ready
- Security: JWT + bcrypt
- DevOps: Docker Compose
- Mobile: React Native/Expo can consume the same REST API

## Run with Docker
1. Install Docker Desktop.
2. From this directory run `docker compose up --build`.
3. API docs: http://localhost:8000/docs
4. Backend health: http://localhost:8000/health

## Run frontend
`cd frontend`
`npm install`
`npm run dev`
Open http://localhost:3000.

The frontend expects a JWT in localStorage under `token`. Register/login through the API first.

## API flow
1. POST `/auth/register`
2. POST `/auth/login`
3. Store returned token in localStorage.
4. POST `/resumes/upload` with PDF/DOCX/TXT.
5. GET `/resumes`.
6. Recruiter creates jobs with POST `/jobs`.
7. Candidate gets match score via GET `/jobs/{job_id}/match?resume_id={resume_id}`.
8. Candidate applies using POST `/applications?job_id={job_id}`.

## MongoDB
The compose stack includes MongoDB for future document-oriented analytics, resume snapshots, recommendation logs and audit events. The current transactional entities are stored in PostgreSQL; this separation is intentional.

## AWS deployment blueprint
- Frontend: AWS Amplify or S3 + CloudFront
- Backend: ECS Fargate behind Application Load Balancer
- PostgreSQL: Amazon RDS
- MongoDB: MongoDB Atlas or Amazon DocumentDB
- Files: S3
- Secrets: AWS Secrets Manager
- Monitoring: CloudWatch

## Important
This is a functional MVP foundation, not a claim of a finished production SaaS. Before production use, add refresh-token rotation, rate limiting, virus scanning, S3 uploads, background processing, stronger ATS scoring, embeddings/vector search, recruiter dashboards, tests, CI/CD and observability.
