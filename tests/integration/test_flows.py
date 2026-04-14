import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
from app.main import app
from app.core.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="module")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    del app.dependency_overrides[get_db]

def test_create_inventory_flow(client):
    # 1. Create Jenis
    response = client.post("/jenis-barang/", json={"nama_jenis": "Elektronik"})
    assert response.status_code == 201
    jenis_id = response.json()["id_jenis"]

    # 2. Create Merek
    response = client.post("/merek/", json={"nama_merek": "Sony"})
    assert response.status_code == 201
    merek_id = response.json()["id_merek"]

    # 3. Create Satuan
    response = client.post("/satuan/", json={"nama_satuan": "Unit"})
    assert response.status_code == 201
    satuan_id = response.json()["id_satuan"]

    # 4. Create Supplier
    response = client.post("/supplier/", json={"nama_supplier": "PT Jaya", "alamat": "Jl. Sudirman", "telp": "021-123"})
    assert response.status_code == 201
    supplier_id = response.json()["id_supplier"]

    # 5. Create Barang
    response = client.post("/barang/", json={
        "nama_barang": "Laptop VR",
        "id_jenis": jenis_id,
        "id_merek": merek_id,
        "id_satuan": satuan_id,
        "harga_jual": 15000000
    })
    assert response.status_code == 201
    barang_id = response.json()["id_barang"]

    # 6. Check Stock (Initial)
    response = client.get(f"/stok/{barang_id}")
    assert response.json()["jumlah_stok"] == 0

    # 7. Incoming Goods (Barang Masuk)
    response = client.post("/barang-masuk/", json={
        "id_supplier": supplier_id,
        "items": [
            {"id_barang": barang_id, "jumlah": 10, "harga_beli": 12000000}
        ]
    })
    assert response.status_code == 201
    
    # 8. Check Stock (After Incoming)
    response = client.get(f"/stok/{barang_id}")
    assert response.json()["jumlah_stok"] == 10

    # 9. Sale (Penjualan)
    response = client.post("/penjualan/", json={
        "items": [
            {"id_barang": barang_id, "jumlah": 2, "harga_jual_saat_ini": 15500000}
        ]
    })
    assert response.status_code == 201

    # 10. Check Stock (After Sale)
    response = client.get(f"/stok/{barang_id}")
    assert response.json()["jumlah_stok"] == 8
