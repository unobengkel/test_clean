from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.transactions import BarangMasukService, PenjualanService
from app.schemas.transactions import BarangMasukCreate, BarangMasuk, PenjualanCreate, Penjualan

router_masuk = APIRouter(prefix="/barang-masuk", tags=["Barang Masuk"])

@router_masuk.get("/", response_model=List[BarangMasuk])
def get_all(db: Session = Depends(get_db)):
    return BarangMasukService(db).get_all()

@router_masuk.get("/{id_masuk}", response_model=BarangMasuk)
def get_by_id(id_masuk: int, db: Session = Depends(get_db)):
    return BarangMasukService(db).get_by_id(id_masuk)

@router_masuk.post("/", response_model=BarangMasuk, status_code=201)
def create(data: BarangMasukCreate, db: Session = Depends(get_db)):
    return BarangMasukService(db).create(data)


router_penjualan = APIRouter(prefix="/penjualan", tags=["Penjualan"])

@router_penjualan.get("/", response_model=List[Penjualan])
def get_all(db: Session = Depends(get_db)):
    return PenjualanService(db).get_all()

@router_penjualan.get("/{id_penjualan}", response_model=Penjualan)
def get_by_id(id_penjualan: int, db: Session = Depends(get_db)):
    return PenjualanService(db).get_by_id(id_penjualan)

@router_penjualan.post("/", response_model=Penjualan, status_code=201)
def create(data: PenjualanCreate, db: Session = Depends(get_db)):
    return PenjualanService(db).create(data)
