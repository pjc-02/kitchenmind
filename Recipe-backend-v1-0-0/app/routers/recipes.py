from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select, delete
from app.database import get_session
from app.models import Recipe, Ingredient, RecipeIngredientLink
from app.schemas import RecipeCreate, RecipeUpdate

router = APIRouter(prefix="/recipes", tags=["recipes"])


@router.post("/")
def create_recipe(data: RecipeCreate, session: Session = Depends(get_session)):
    try:
        recipe = Recipe(
            title=data.title,
            description=data.description,
            instructions=data.instructions,
            
        )

        # Load ingredient objects by IDs
        ingredients = session.exec(
            select(Ingredient).where(Ingredient.id.in_(data.ingredient_ids or []))
        ).all()
        recipe.ingredients = ingredients

        session.add(recipe)
        session.commit()
        session.refresh(recipe)
        return recipe
    except Exception as e:
        print("💥 ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
def get_all_recipes(session: Session = Depends(get_session)):
    return session.exec(select(Recipe)).all()


# ✅ New get-by-id API
@router.get("/{recipe_id}")
def get_recipe_by_id(recipe_id: int, session: Session = Depends(get_session)):
    recipe = session.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Fetch ingredient list explicitly (helpful if lazy load issues occur)
    ingredient_links = session.exec(
        select(Ingredient)
        .join(RecipeIngredientLink)
        .where(RecipeIngredientLink.recipe_id == recipe_id)
    ).all()

    return {
        "id": recipe.id,
        "title": recipe.title,
        "description": recipe.description,
        "instructions": recipe.instructions,
        "ingredients": [ing.name for ing in ingredient_links]  # list of names
    }


@router.put("/{recipe_id}")
def update_recipe(recipe_id: int, recipe_update: RecipeUpdate, session: Session = Depends(get_session)):
    db_recipe = session.get(Recipe, recipe_id)
    if not db_recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    update_data = recipe_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        if hasattr(db_recipe, key):
            setattr(db_recipe, key, value)

    # If updating ingredients
    if "ingredient_ids" in update_data:
        # Remove old links
        session.exec(
            delete(RecipeIngredientLink).where(RecipeIngredientLink.recipe_id == recipe_id)
        )
        # Add new links
        for ing_id in update_data["ingredient_ids"]:
            link = RecipeIngredientLink(recipe_id=recipe_id, ingredient_id=ing_id)
            session.add(link)

    session.commit()
    session.refresh(db_recipe)
    return db_recipe


@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(recipe_id: int, session: Session = Depends(get_session)):
    recipe = session.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Delete links
    session.exec(
        delete(RecipeIngredientLink).where(RecipeIngredientLink.recipe_id == recipe_id)
    )

    # Delete recipe
    session.delete(recipe)
    session.commit()

    return None  # 204 No Content
