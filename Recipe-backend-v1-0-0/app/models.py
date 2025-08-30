from typing import Optional, List
from datetime import date

from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy.orm import Mapped


#  Join Table (many-to-many)
class RecipeIngredientLink(SQLModel, table=True):
    recipe_id: Optional[int] = Field(default=None, foreign_key="recipe.id", primary_key=True)
    ingredient_id: Optional[int] = Field(default=None, foreign_key="ingredient.id",ondelete="CASCADE", primary_key=True)


#  Ingredient: no relationship back to Recipe
class Ingredient(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    quantity: str
    expiry_date: Optional[date] = None
    store: Optional[str] = None


#  Recipe: unidirectional relationship to Ingredient
class Recipe(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    instructions: str
    ingredients: Mapped[List[Ingredient]] = Relationship(link_model=RecipeIngredientLink)




    
