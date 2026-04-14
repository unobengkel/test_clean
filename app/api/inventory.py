from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.services.inventory import JenisBarangService, MerekService, SatuanService, SupplierService, BarangService, StokService
from app.schemas.inventory import (
    JenisBarangCreate, JenisBarang,
    MerekCreate, Merek,
    SatuanCreate, Satuan,
    SupplierCreate, Supplier,
    BarangCreate, Barang,
    Stok
)

# --- Jenis Barang ---
router_jenis = APIRouter(prefix="/jenis-barang", tags=["Jenis Barang"])

@router_jenis.get("/", response_model=List[JenisBarang])
def get_all(db: Session = Depends(get_db)):
    return JenisBarangService(db).get_all()

@router_jenis.get("/{id_jenis}", response_model=JenisBarang)
def get_by_id(id_jenis: int, db: Session = Depends(get_db)):
    return JenisBarangService(db).get_by_id(id_jenis)

@router_jenis.post("/", response_model=JenisBarang, status_code=201)
def create(data: JenisBarangCreate, db: Session = Depends(get_db)):
    return JenisBarangService(db).create(data)

@router_jenis.delete("/{id_jenis}", status_code=204)
def delete(id_jenis: int, db: Session = Depends(get_db)):
    JenisBarangService(db).delete(id_jenis)


# --- Merek ---
router_merek = APIRouter(prefix="/merek", tags=["Merek"])

@router_merek.get("/", response_model=List[Merek])
def get_all(db: Session = Depends(get_db)):
    return MerekService(db).get_all()

@router_merek.get("/{id_merek}", response_model=Merek)
def get_by_id(id_merek: int, db: Session = Depends(get_db)):
    return MerekService(db).get_by_id(id_merek)

@router_merek.post("/", response_model=Merek, status_code=201)
def create(data: MerekCreate, db: Session = Depends(get_db)):
    return MerekService(db).create(data)

@router_merek.delete("/{id_merek}", status_code=204)
def delete(id_merek: int, db: Session = Depends(get_db)):
    MerekService(db).delete(id_merek)


# --- Satuan ---
router_satuan = APIRouter(prefix="/satuan", tags=["Satuan"])

@router_satuan.get("/", response_model=List[Satuan])
def get_all(db: Session = Depends(get_db)):
    return SatuanService(db).get_all()

@router_satuan.get("/{id_satuan}", response_model=Satuan)
def get_by_id(id_satuan: int, db: Session = Depends(get_db)):
    return SatuanService(db).get_by_id(id_satuan)

@router_satuan.post("/", response_model=Satuan, status_code=201)
def create(data: SatuanCreate, db: Session = Depends(get_db)):
    return SatuanService(db).create(data)

@router_satuan.delete("/{id_satuan}", status_code=204)
def delete(id_satuan: int, db: Session = Depends(get_db)):
    SatuanService(db).delete(id_satuan)


# --- Supplier ---
router_supplier = APIRouter(prefix="/supplier", tags=["Supplier"])

@router_supplier.get("/", response_model=List[Supplier])
def get_all(db: Session = Depends(get_db)):
    return SupplierService(db).get_all()

@router_supplier.get("/{id_supplier}", response_model=Supplier)
def get_by_id(id_supplier: int, db: Session = Depends(get_db)):
    return SupplierService(db).get_by_id(id_supplier)

@router_supplier.post("/", response_model=Supplier, status_code=201)
def create(data: SupplierCreate, db: Session = Depends(get_db)):
    return SupplierService(db).create(data)

@router_supplier.delete("/{id_supplier}", status_code=204)
def delete(id_supplier: int, db: Session = Depends(get_db)):
    SupplierService(db).delete(id_supplier)


# --- Barang ---
router_barang = APIRouter(prefix="/barang", tags=["Barang"])

@router_barang.get("/", response_model=List[Barang])
def get_all(db: Session = Depends(get_db)):
    return BarangService(db).get_all()

@router_barang.get("/{id_barang}", response_model=Barang)
def get_by_id(id_barang: int, db: Session = Depends(get_db)):
    return BarangService(db).get_by_id(id_barang)

@router_barang.post("/", response_model=Barang, status_code=201)
def create(data: BarangCreate, db: Session = Depends(get_db)):
    return BarangService(db).create(data)

@router_barang.delete("/{id_barang}", status_code=204)
def delete(id_barang: int, db: Session = Depends(get_db)):
    BarangService(db).delete(id_barang)


# --- Stok ---
router_stok = APIRouter(prefix="/stok", tags=["Stok"])

@router_stok.get("/", response_model=List[Stok])
def get_all(db: Session = Depends(get_db)):
    return StokService(db).get_all()

@router_stok.get("/{id_barang}", response_model=Stok)
def get_by_barang(id_barang: int, db: Session = Depends(get_db)):
    return StokService(db).get_by_barang(id_barang)
