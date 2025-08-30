from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.models import Ingredient, RecipeIngredientLink, Recipe
from app.database import get_session
from fastapi import HTTPException, status


router = APIRouter(prefix="/ingredients", tags=["ingredients"])

@router.post("/")
def add_ingredient(ingredient: Ingredient, session: Session = Depends(get_session)):
    session.add(ingredient)
    session.commit()
    session.refresh(ingredient)
    return ingredient

@router.get("/")
def list_ingredients(session: Session = Depends(get_session)):
    return session.exec(select(Ingredient)).all()

@router.get("/{ingredient_id}", response_model=Ingredient)
def get_ingredient(ingredient_id: int, session: Session = Depends(get_session)):
    ingredient = session.get(Ingredient, ingredient_id)
    if not ingredient:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    return ingredient

@router.put("/{ingredient_id}")
def update_ingredient(
    ingredient_id: int,
    updated_ingredient: Ingredient,
    session: Session = Depends(get_session)
):
    # Find the existing ingredient
    db_ingredient = session.get(Ingredient, ingredient_id)
    if not db_ingredient:
        raise HTTPException(status_code=404, detail="Ingredient not found")

    # Update fields
    db_ingredient.name = updated_ingredient.name
    db_ingredient.quantity = updated_ingredient.quantity
    db_ingredient.expiry_date = updated_ingredient.expiry_date
    db_ingredient.store = updated_ingredient.store

    session.commit()
    session.refresh(db_ingredient)
    return db_ingredient


@router.delete("/{ingredient_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ingredient(ingredient_id: int, session: Session = Depends(get_session)):
    link_q = session.exec(
    select(RecipeIngredientLink.recipe_id).where(RecipeIngredientLink.ingredient_id == ingredient_id)
    )
    print("!!!!",link_q)
    recipe_ids = [row for row in link_q.all()]
    if recipe_ids:
        # Optionally, fetch recipe titles here as well for clarity
        recipes = session.exec(
            select(Recipe).where(Recipe.id.in_(recipe_ids))
        ).all()
        recipe_titles = [r.title for r in recipes]
        raise HTTPException(
        status_code=409,
        detail=f"Ingredient is used in recipes: {recipe_titles}. Remove it before deletion."
         )

    # Fetch the ingredient
    ingredient = session.get(Ingredient, ingredient_id)
    if not ingredient:
        raise HTTPException(status_code=404, detail="Ingredient not found")

    # Delete the ingredient
    session.delete(ingredient)
    session.commit()
    return None  # HTTP 204 No Content