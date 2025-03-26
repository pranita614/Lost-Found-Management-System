from django.shortcuts import render , redirect ,get_object_or_404
from apps.found.models import Item 
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from apps.found.forms import ItemSubmission

@login_required(login_url="login") 
def claimNow(request,id):
    item=Item.objects.get(id=id)
    if request.method == "POST":
        if 'delete' in request.POST:
            if request.user == item.user:
                item.delete()
                return redirect("home")
            else :
                return redirect("claimNow",item.id)
            
        if "edit" in request.POST:
            return redirect("Claim:editFoundItem" ,id=item.id)

        
    return render(request,'claimNow.html',{"item":item})


def editFoundItem(request,id):
    item=get_object_or_404(Item, id=id)
    form = ItemSubmission(request.POST,request.FILES , instance=item)
    if request.method=="POST":
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ItemSubmission(instance=item)

    return render(request,"editFoundItem.html" , {"item":item,"form":form})
