from django.shortcuts import render , redirect
from .forms import UserRegisterForm
from django.contrib.auth import logout
# Create your views here.
def register(request):
    if request.method == "POST":
         # Process registration data here
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            # You might want to redirect to a success page or login page after registration
            return redirect("login")  # Assuming you have a URL pattern named 'login'
    else:
        form = UserRegisterForm()
        return render(request, 'register.html', {'form': form})
    return render(request, "register.html", {"form":form})
def logout_view(req):
    logout(req)
    return redirect("login")