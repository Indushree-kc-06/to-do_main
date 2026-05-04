from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from .forms import SignupForm
from django.contrib import messages

# Create your views here.

def signup(request):
    print("Signup view called with method:", request.method)
    if request.method == 'POST':
        form = SignupForm(request.POST)
        print("FormErrors:", form.errors)
        if form.is_valid():
            form.save()
            messages.success(request, 'Signup successfully Done!')
            return redirect('home')  # Redirect to the same page or any other page
    else:
            
        form = SignupForm()
    
    return render(request, 'signup_form.html', {'form':form})

    #signup_template = loader.get_template('signup_form.html')
    #return HttpResponse(signup_template.render())

def signin(request):
    return HttpResponse("Hello world Sign In!")