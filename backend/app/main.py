import json
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Header
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.db import Base, engine, SessionLocal, User, Resume, Job, Application
from app.schemas.auth import RegisterIn, LoginIn
from app.core.security import hash_password, verify_password, create_token, decode_token
from app.services.resume_parser import extract_text, extract_skills, ats_score

Base.metadata.create_all(engine)
app = FastAPI(title="AI Resume & Job Matching API", version="1.0.0")

def db():
    s=SessionLocal()
    try: yield s
    finally: s.close()

def current_user(authorization: str = Header(...), session: Session = Depends(db)):
    if not authorization.startswith("Bearer "): raise HTTPException(401,"Invalid authorization")
    try: p=decode_token(authorization.split(" ",1)[1]); u=session.get(User,int(p["sub"]))
    except Exception: raise HTTPException(401,"Invalid token")
    if not u: raise HTTPException(401,"User not found")
    return u

@app.get("/health")
def health(): return {"status":"ok"}

@app.post("/auth/register")
def register(body: RegisterIn, session: Session=Depends(db)):
    if session.scalar(select(User).where(User.email==body.email)): raise HTTPException(409,"Email already registered")
    u=User(name=body.name,email=body.email,password_hash=hash_password(body.password),role=body.role)
    session.add(u); session.commit(); session.refresh(u)
    return {"id":u.id,"token":create_token(u.id,u.role),"role":u.role}

@app.post("/auth/login")
def login(body: LoginIn, session: Session=Depends(db)):
    u=session.scalar(select(User).where(User.email==body.email))
    if not u or not verify_password(body.password,u.password_hash): raise HTTPException(401,"Invalid credentials")
    return {"id":u.id,"token":create_token(u.id,u.role),"role":u.role,"name":u.name}

@app.post("/resumes/upload")
def upload_resume(file: UploadFile=File(...), user=Depends(current_user), session: Session=Depends(db)):
    data=file.file.read(); text=extract_text(file.filename or "resume.txt",data); skills=extract_skills(text); score=ats_score(text)
    r=Resume(user_id=user.id,filename=file.filename or "resume",text=text,skills=json.dumps(skills),ats_score=score)
    session.add(r); session.commit(); session.refresh(r)
    return {"id":r.id,"filename":r.filename,"skills":skills,"ats_score":score}

@app.get("/resumes")
def resumes(user=Depends(current_user), session: Session=Depends(db)):
    return [{"id":r.id,"filename":r.filename,"skills":json.loads(r.skills or "[]"),"ats_score":r.ats_score} for r in session.scalars(select(Resume).where(Resume.user_id==user.id)).all()]

@app.post("/jobs")
def create_job(title:str, company:str, description:str, required_skills:str, location:str="Remote", user=Depends(current_user), session:Session=Depends(db)):
    if user.role != "recruiter": raise HTTPException(403,"Recruiter access required")
    j=Job(title=title,company=company,description=description,required_skills=required_skills,location=location); session.add(j); session.commit(); session.refresh(j)
    return {"id":j.id,"title":j.title,"company":j.company}

@app.get("/jobs")
def jobs(session:Session=Depends(db)):
    return [{"id":j.id,"title":j.title,"company":j.company,"description":j.description,"required_skills":j.required_skills,"location":j.location} for j in session.scalars(select(Job)).all()]

@app.get("/jobs/{job_id}/match")
def match(job_id:int, resume_id:int, user=Depends(current_user), session:Session=Depends(db)):
    r=session.get(Resume,resume_id); j=session.get(Job,job_id)
    if not r or r.user_id != user.id or not j: raise HTTPException(404,"Resume or job not found")
    have=set(json.loads(r.skills or "[]")); need={x.strip().lower() for x in j.required_skills.split(",") if x.strip()}; matched=sorted(have & need); missing=sorted(need-have)
    score=round(len(matched)/len(need)*100,1) if need else 0
    return {"job_id":job_id,"resume_id":resume_id,"match_score":score,"matched_skills":matched,"skill_gaps":missing,"recommendations":[f"Learn {x}" for x in missing]}

@app.post("/applications")
def apply(job_id:int, user=Depends(current_user), session:Session=Depends(db)):
    if not session.get(Job,job_id): raise HTTPException(404,"Job not found")
    a=Application(user_id=user.id,job_id=job_id); session.add(a); session.commit(); session.refresh(a); return {"id":a.id,"status":a.status}

@app.get("/applications")
def applications(user=Depends(current_user), session:Session=Depends(db)):
    return [{"id":a.id,"job_id":a.job_id,"status":a.status} for a in session.scalars(select(Application).where(Application.user_id==user.id)).all()]
