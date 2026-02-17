
from django.shortcuts import render, redirect, get_object_or_404
from .models import Recipe

def recipe_list(request):
    recipes = Recipe.objects.all()
    return render(request, 'recipes/recipe_list.html', {'recipes': recipes})

def add_recipe(request):
    if request.method == 'POST':
        Recipe.objects.create(
            name=request.POST['name'],
            category=request.POST['category'],
            ingredients=request.POST['ingredients'],
            steps=request.POST['steps']
        )
        return redirect('recipe_list')
    return render(request, 'recipes/add_recipe.html')

def edit_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        recipe.name = request.POST['name']
        recipe.category = request.POST['category']
        recipe.ingredients = request.POST['ingredients']
        recipe.steps = request.POST['steps']
        recipe.save()
        return redirect('recipe_list')
    return render(request, 'recipes/edit_recipe.html', {'recipe': recipe})

def delete_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    recipe.delete()
    return redirect('recipe_list')

def search_recipe(request):
    q = request.GET.get('q')
    recipes = Recipe.objects.filter(name__icontains=q) | Recipe.objects.filter(category__icontains=q)
    return render(request, 'recipes/recipe_list.html', {'recipes': recipes})

