![Python Badge](https://img.shields.io/badge/Python-3.11-informational)
![FastAPI Version](https://img.shields.io/badge/fastapi-0.136.0-05998b?logo=fastapi&logoColor=white)

# Leadclean FastAPI Portfolio
A FastAPI tool to automate, and clean marketing contact lists.<br />
This project was created in less than 24h, using Gemini AI.

## Motivation
I created this project to:
- improve my Python skills,
- improve my AI utilization in a development context,
- improve my FastAPI skills, based on my Django background,
- show my skills to recruiters.

## Live Deployment
Available on [https://leadclean-fastapi-portfolio.onrender.com/docs](https://leadclean-fastapi-portfolio.onrender.com/docs)<br/>
> **Server Hosting:** Hosted and running 24/7 on [**render.com**](https://render.com/).

## Getting Started (Local Development)
### Prerequisites
- Docker

### Run the project
```bash
docker build -t leadclean-dev . && docker run -p 8000:8000 leadclean-dev
```
The server will be running on `http://localhost:8000`.
