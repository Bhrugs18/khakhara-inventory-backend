from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="Khakhara Inventory Management", version="1.0.0")

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

ingredients_db = {}
batches_db = {}
inventory_db = {}

class Ingredient(BaseModel):
    id: Optional[str] = None
    name: str
    unit: str  # kg, grams, liters, etc.
    cost_per_unit: float
    supplier: Optional[str] = None
    created_at: Optional[datetime] = None

class IngredientCreate(BaseModel):
    name: str
    unit: str
    cost_per_unit: float
    supplier: Optional[str] = None

class ProductionBatch(BaseModel):
    id: Optional[str] = None
    batch_number: str
    production_date: datetime
    quantity_produced: float  # in kg
    ingredients_used: dict  # ingredient_id -> quantity_used
    quality_grade: str  # A, B, C
    notes: Optional[str] = None
    created_at: Optional[datetime] = None

class ProductionBatchCreate(BaseModel):
    batch_number: str
    production_date: datetime
    quantity_produced: float
    ingredients_used: dict
    quality_grade: str
    notes: Optional[str] = None

class InventoryItem(BaseModel):
    id: Optional[str] = None
    item_type: str  # "ingredient" or "finished_product"
    item_id: str  # ingredient_id or batch_id
    current_stock: float
    minimum_stock: float
    location: Optional[str] = None
    last_updated: Optional[datetime] = None

class InventoryItemCreate(BaseModel):
    item_type: str
    item_id: str
    current_stock: float
    minimum_stock: float
    location: Optional[str] = None


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

@app.post("/api/ingredients", response_model=Ingredient)
async def create_ingredient(ingredient: IngredientCreate):
    ingredient_id = str(uuid.uuid4())
    new_ingredient = Ingredient(
        id=ingredient_id,
        name=ingredient.name,
        unit=ingredient.unit,
        cost_per_unit=ingredient.cost_per_unit,
        supplier=ingredient.supplier,
        created_at=datetime.now()
    )
    ingredients_db[ingredient_id] = new_ingredient
    return new_ingredient

@app.get("/api/ingredients", response_model=List[Ingredient])
async def get_ingredients():
    return list(ingredients_db.values())

@app.get("/api/ingredients/{ingredient_id}", response_model=Ingredient)
async def get_ingredient(ingredient_id: str):
    if ingredient_id not in ingredients_db:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    return ingredients_db[ingredient_id]

@app.put("/api/ingredients/{ingredient_id}", response_model=Ingredient)
async def update_ingredient(ingredient_id: str, ingredient: IngredientCreate):
    if ingredient_id not in ingredients_db:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    
    updated_ingredient = Ingredient(
        id=ingredient_id,
        name=ingredient.name,
        unit=ingredient.unit,
        cost_per_unit=ingredient.cost_per_unit,
        supplier=ingredient.supplier,
        created_at=ingredients_db[ingredient_id].created_at
    )
    ingredients_db[ingredient_id] = updated_ingredient
    return updated_ingredient

@app.delete("/api/ingredients/{ingredient_id}")
async def delete_ingredient(ingredient_id: str):
    if ingredient_id not in ingredients_db:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    del ingredients_db[ingredient_id]
    return {"message": "Ingredient deleted successfully"}

@app.post("/api/batches", response_model=ProductionBatch)
async def create_batch(batch: ProductionBatchCreate):
    batch_id = str(uuid.uuid4())
    new_batch = ProductionBatch(
        id=batch_id,
        batch_number=batch.batch_number,
        production_date=batch.production_date,
        quantity_produced=batch.quantity_produced,
        ingredients_used=batch.ingredients_used,
        quality_grade=batch.quality_grade,
        notes=batch.notes,
        created_at=datetime.now()
    )
    batches_db[batch_id] = new_batch
    return new_batch

@app.get("/api/batches", response_model=List[ProductionBatch])
async def get_batches():
    return list(batches_db.values())

@app.get("/api/batches/{batch_id}", response_model=ProductionBatch)
async def get_batch(batch_id: str):
    if batch_id not in batches_db:
        raise HTTPException(status_code=404, detail="Batch not found")
    return batches_db[batch_id]

@app.put("/api/batches/{batch_id}", response_model=ProductionBatch)
async def update_batch(batch_id: str, batch: ProductionBatchCreate):
    if batch_id not in batches_db:
        raise HTTPException(status_code=404, detail="Batch not found")
    
    updated_batch = ProductionBatch(
        id=batch_id,
        batch_number=batch.batch_number,
        production_date=batch.production_date,
        quantity_produced=batch.quantity_produced,
        ingredients_used=batch.ingredients_used,
        quality_grade=batch.quality_grade,
        notes=batch.notes,
        created_at=batches_db[batch_id].created_at
    )
    batches_db[batch_id] = updated_batch
    return updated_batch

@app.delete("/api/batches/{batch_id}")
async def delete_batch(batch_id: str):
    if batch_id not in batches_db:
        raise HTTPException(status_code=404, detail="Batch not found")
    del batches_db[batch_id]
    return {"message": "Batch deleted successfully"}

@app.post("/api/inventory", response_model=InventoryItem)
async def create_inventory_item(item: InventoryItemCreate):
    item_id = str(uuid.uuid4())
    new_item = InventoryItem(
        id=item_id,
        item_type=item.item_type,
        item_id=item.item_id,
        current_stock=item.current_stock,
        minimum_stock=item.minimum_stock,
        location=item.location,
        last_updated=datetime.now()
    )
    inventory_db[item_id] = new_item
    return new_item

@app.get("/api/inventory", response_model=List[InventoryItem])
async def get_inventory():
    return list(inventory_db.values())

@app.get("/api/inventory/{item_id}", response_model=InventoryItem)
async def get_inventory_item(item_id: str):
    if item_id not in inventory_db:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return inventory_db[item_id]

@app.put("/api/inventory/{item_id}", response_model=InventoryItem)
async def update_inventory_item(item_id: str, item: InventoryItemCreate):
    if item_id not in inventory_db:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    
    updated_item = InventoryItem(
        id=item_id,
        item_type=item.item_type,
        item_id=item.item_id,
        current_stock=item.current_stock,
        minimum_stock=item.minimum_stock,
        location=item.location,
        last_updated=datetime.now()
    )
    inventory_db[item_id] = updated_item
    return updated_item

@app.delete("/api/inventory/{item_id}")
async def delete_inventory_item(item_id: str):
    if item_id not in inventory_db:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    del inventory_db[item_id]
    return {"message": "Inventory item deleted successfully"}

@app.get("/api/dashboard")
async def get_dashboard():
    total_ingredients = len(ingredients_db)
    total_batches = len(batches_db)
    total_inventory_items = len(inventory_db)
    
    low_stock_items = [
        item for item in inventory_db.values() 
        if item.current_stock <= item.minimum_stock
    ]
    
    recent_batches = sorted(
        batches_db.values(), 
        key=lambda x: x.production_date, 
        reverse=True
    )[:5]
    
    return {
        "total_ingredients": total_ingredients,
        "total_batches": total_batches,
        "total_inventory_items": total_inventory_items,
        "low_stock_count": len(low_stock_items),
        "low_stock_items": low_stock_items,
        "recent_batches": recent_batches
    }
