from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string
from apps.found.models import Item
from apps.found.forms import ItemSubmission
from django.utils.timezone import now
import uuid


def claim_mail(user, item, claim_id, claimant, claim_date):
    email_body = render_to_string("mail_template.html", {
        "user_name": user.username,
        "item_name": item,
        "claim_id": claim_id,
        "claimant_name": claimant.username,
        "claimant_contact": claimant.phone_number,
        "claim_date": claim_date,
        "website_name": settings.WEBSITE_NAME,
    })

    #send_mail(
     #   subject="Action Required – Claim Raised for Your Registered Item",
      #  message="A claim has been raised for your item.",  # Plain text fallback
       # from_email=settings.EMAIL_HOST_USER,
        #recipient_list=[user.email],
        #html_message=email_body,  # Use HTML email
        #fail_silently=False,
    #)


@login_required(login_url="login")
def claimNow(request, id):
    item = get_object_or_404(Item, id=id)

    if request.method == "POST":
        if "delete" in request.POST:
            if request.user == item.user:
                item.delete()
                return redirect("home")
            else:
                messages.error(request, "You are not authorized to delete this item.")
                return redirect("Claim:claimNow", item.id)

        elif "edit" in request.POST:
            return redirect("Claim:editFoundItem", id=item.id)

        elif "claim" in request.POST:
            if request.user == item.user:
                messages.error(request, "You cannot claim your own item.")
                return redirect("Claim:claimNow", item.id)

            claim_id = uuid.uuid4().hex[:8]  # Unique claim ID
            claim_mail(item.user, item.item_name, claim_id, request.user, now())
            messages.success(request, "Claim request sent successfully.")
            return redirect("home")

        elif "claimed" in request.POST:
            if request.user == item.user:
                item.delete()
                return redirect("home")
            else:
                messages.error(request, "You are not authorized to delete this item.")
                return redirect("Claim:claimNow", item.id)

    return render(request, "claimNow.html", {"item": item})


def editFoundItem(request, id):
    item = get_object_or_404(Item, id=id)
    if request.method == "POST":
        form = ItemSubmission(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ItemSubmission(instance=item)

    return render(request, "editFoundItem.html", {"item": item, "form": form})
