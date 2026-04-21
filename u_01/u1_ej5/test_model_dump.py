from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    
item=Item(name="Test Item", price=10.0)
item_id= 505

# item_dict = item.model_dump()
# print(item_dict)

resultado = {"item_id": item_id, **item.model_dump()}
print(resultado)