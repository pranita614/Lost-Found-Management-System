from django.shortcuts import render ,redirect
from .models import Item
from LostAndFound import views
from .forms import ItemSubmission
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required(login_url="login")  
def itemFound(request):
    if request.method == 'POST':
        print("✅ Received POST request") 

        form = ItemSubmission(request.POST, request.FILES)
        if form.is_valid():
            print("✅ Form is valid") 
            
            item = form.save(commit=False)  # Don't save yet

            if request.user.is_authenticated:
                print(f"✅ Logged-in user: {request.user}") 
                item.user = request.user 
            else:
                print("User is not authenticated!")  
                messages.error(request, "You must be logged in to submit.")

            item.save() 
            messages.success(request, "Item submitted successfully!")
            return redirect('home')

        else:
            print(f"Form Errors: {form.errors}")  

    else:
        form = ItemSubmission()


    return render(request,"reportFound.html" ,{"form":form})

