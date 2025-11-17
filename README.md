📋 Project Overview
QuickHire is a production-ready Django REST API for a modern job portal platform. It enables employers to post job listings and applicants to search, apply for jobs, and track their application status in real-time.

Built with:

Backend: Django 5.2.8 + Django REST Framework 3.14.0

Authentication: JWT (JSON Web Tokens)

Database: SQLite (Development) / MySQL/PostgreSQL (Production)

API Documentation: Swagger UI + ReDoc

File Uploads: Resume/CV storage system

✨ Key Features
🔐 Authentication & Authorization
User registration with role-based access (employer/applicant)

JWT token-based authentication with refresh mechanism

Secure password hashing and validation

Custom user model with role field

💼 Job Management
Employers can post, edit, and delete job listings

Search jobs by title or location

Filter jobs by type (full-time, part-time, contract)

View all applicants for posted jobs

Job activation/deactivation

📝 Job Applications
Applicants can browse and search available jobs

File upload system for resumes (PDF, DOC, DOCX)

Submit cover letters with applications

Prevent duplicate applications

Application status tracking (pending, accepted, rejected, interview)

📊 Admin Dashboard
Django admin panel with customized views

User management with role filtering

Job management with search and filtering

Application tracking and status updates

Comprehensive admin actions

📚 API Documentation
Interactive Swagger UI at /api/docs/

ReDoc documentation at /api/redoc/

OpenAPI schema at /api/schema/

Complete endpoint documentation with examples

🔍 Advanced Features
Pagination (configurable page size)

Database query optimization with indexing

Unique constraints to prevent duplicates

Role-based permission classes

Error handling with meaningful messages

CORS support for frontend integration
