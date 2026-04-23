from fastapi.testclient import TestClient
from backend.main import app
import uuid

client = TestClient(app)

print("Starting E2E tests...")

# 1. Add product
response = client.post("/products/", json={"name": "Test Laptop", "model": "T-100", "warranty_months": 12})
assert response.status_code == 200, f"Expected 200, got {response.status_code}"
product = response.json()
product_id = product["id"]
print("✓ Add product passed")

# 2. Get product
response = client.get("/products/")
assert response.status_code == 200
print("✓ Get product list passed")

# 3. Register warranty
serial = str(uuid.uuid4())[:8]
response = client.post("/warranties/", json={
    "product_id": product_id,
    "serial_number": serial,
    "purchase_date": "2026-04-23",
    "customer_contact": "test@example.com"
})
assert response.status_code == 200
print("✓ Register warranty passed")

# 4. Lookup warranty
response = client.get(f"/warranties/{serial}")
assert response.status_code == 200
print("✓ Lookup warranty passed")

# 5. Update product
response = client.put(f"/products/{product_id}", json={"name": "Test Laptop Pro", "model": "T-200", "warranty_months": 24})
assert response.status_code == 200
assert response.json()["name"] == "Test Laptop Pro"
print("✓ Update product passed")

# 6. Delete product with warranty (should fail)
response = client.delete(f"/products/{product_id}")
assert response.status_code == 400
print("✓ Delete product with warranty (fail case) passed")

# 7. Add dummy product and delete it
response = client.post("/products/", json={"name": "Dummy", "model": "D-1", "warranty_months": 1})
dummy_id = response.json()["id"]
response = client.delete(f"/products/{dummy_id}")
assert response.status_code == 200
print("✓ Delete product without warranty passed")

print("All E2E tests passed successfully!")
