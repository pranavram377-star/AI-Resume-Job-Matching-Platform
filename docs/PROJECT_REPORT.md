# Project Report

## Objective
Build an AI-assisted platform that analyzes resumes, identifies skills, scores ATS compatibility, matches candidates to jobs, highlights skill gaps and tracks applications.

## Functional modules
1. Candidate registration/login.
2. Recruiter registration/login.
3. Resume upload and text extraction.
4. Skill extraction.
5. ATS-oriented scoring.
6. Job posting.
7. Resume-job matching.
8. Skill-gap recommendations.
9. Application tracking.
10. Analytics-ready persistence.

## AI upgrade path
Replace keyword matching with sentence-transformer embeddings and cosine similarity. Add an LLM service for structured resume section extraction, job-description normalization and personalized learning recommendations. Store embeddings in a vector database or PostgreSQL pgvector.

## Resume bullet claims after implementing full version
- Developed a full-stack web/mobile application for automated resume analysis and job matching.
- Built FastAPI REST APIs with JWT-based authentication and role-based authorization.
- Designed PostgreSQL transactional models and MongoDB-ready document workflows.
- Implemented resume parsing, skill extraction, ATS scoring and skill-gap recommendations.
- Containerized services with Docker and prepared an AWS deployment architecture.
