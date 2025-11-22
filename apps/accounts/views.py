from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from .forms import RegistrationForm 
from .forms import LoginForm 
from django.http import JsonResponse
from .models import ContactMessage
from django.contrib.auth.decorators import login_required
import re

def send_verification_email(user, request):
    # EMAIL SENDING DISABLED FOR CLEAN RUN
    # token = user.generate_verification_token()
    # verification_url = request.build_absolute_uri(
    #     reverse('accounts:verify_email', args=[token])
    # )
    #
    # message = f"{settings.VERIFICATION_EMAIL_BODY}\n{verification_url}"
    #
    # send_mail(
    #     settings.VERIFICATION_EMAIL_SUBJECT,
    #     message,
    #     settings.EMAIL_HOST_USER,
    #     [user.email],
    #     fail_silently=False,
    # )
    pass


def user_login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)  
            if user is not None:

                # REMOVE EMAIL VERIFICATION REQUIREMENT
                # if not user.is_email_verified:
                #     messages.error(request, "Please verify your email before logging in.")
                #     return render(request, 'accounts/login.html', {
                #         'form': form,
                #         'unverified_email': user.email  
                #     })

                login(request, user)
                return redirect('home')  
            else:
                form.add_error(None, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


def user_register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)  
                              
        if form.is_valid(): 
            phone_number = form.cleaned_data["phone_number"]
            password = form.cleaned_data["password"]
            username = form.cleaned_data["username"].replace(" ","")

            if len(str(phone_number)) !=10:
                messages.error(request, "Please Enter a Valid Phone Number")
                return render(request, "accounts/sign_up.html", {"form": form})

            elif len(password) < 8 or not re.search(r'[A-Z]', password) or not re.search(r'\d', password) or not re.search(r'[@$!%*?&]', password):
                messages.error(request, "Password must be at least 8 characters long, contain an uppercase letter, a number, and a special character (@$!%*?&).")
                return render(request, "accounts/sign_up.html", {"form": form})

            elif len(username) < 4 or len(username) > 20 or not re.match(r"^[a-zA-Z0-9._]+$", username):
                messages.error(request, "Enter Valid Username")
                return render(request, "accounts/sign_up.html", {"form": form})

                
            user = form.save()

            # DISABLE EMAIL SENDING
            # send_verification_email(user, request)

            return redirect('home')   # directly go home or login page
    else:
        form = RegistrationForm()  

    return render(request, "accounts/sign_up.html", {"form": form})  


def waiting_verification(request):
    return render(request, 'accounts/waiting_verification.html')


def resend_verification(request):
    # DISABLE RESEND VERIFICATION (no emails)
    return redirect('accounts:user_login')


def verify_email(request, token):
    # EMAIL VERIFICATION DISABLED
    messages.info(request, "Email verification is disabled in demo mode.")
    return redirect('accounts:user_login')


def check_verification(request):
    User = get_user_model()
    try:
        user = User.objects.get(email=request.GET.get('email'))
        return JsonResponse({'verified': True})   # always true in demo mode
    except User.DoesNotExist:
        return JsonResponse({'verified': False})


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Save message to DB
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        # DISABLE EMAIL SENDING FOR CONTACT FORM
        messages.success(request, 'Thank you! Your message has been saved.')
        return redirect('accounts:contact')
    
    return render(request, 'accounts/contact.html')
