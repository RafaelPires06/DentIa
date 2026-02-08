"""from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from database import Base

class XrayExam(Base):
    __tablename__ = "xray_exams"

    id = Column(Integer, primary_key=True)
    image_path = Column(String)        # Caminho da imagem no servidor
    findings = Column(Text)            # Texto retornado da IA com achados
    treatment_plan = Column(Text)      # Plano de tratamento sugerido
    created_at = Column(DateTime, default=datetime.utcnow)  # Data do upload
"""
from sqlalchemy import Column, Integer, String, Text
from database import Base

class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)
    image = Column(String)
    result = Column(Text)

