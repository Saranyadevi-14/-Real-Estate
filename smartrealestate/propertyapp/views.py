from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Property, Enquiry
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings


def home(request):
    featured = Property.objects.filter(is_approved=True)[:6]
    return render(request, 'propertyapp/home.html', {'featured': featured})


@login_required
def dashboard(request):
    properties = Property.objects.filter(owner=request.user)
    enquiries = Enquiry.objects.filter(user=request.user)
    return render(request, 'propertyapp/dashboard.html', {
        'properties': properties,
        'enquiries': enquiries
    })


@login_required
def add_property(request):
    if request.method == 'POST':
        property = Property(
            owner=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            location=request.POST['location'],
            price=request.POST['price'],
            property_type=request.POST['property_type'],
            bedrooms=request.POST.get('bedrooms'),
            bathrooms=request.POST.get('bathrooms'),
            area_sqft=request.POST.get('area_sqft'),
        )
        property.save()
        messages.success(request, 'Property added! Waiting for admin approval.')
        return redirect('propertyapp:my_properties')
    return render(request, 'propertyapp/add_property.html')


@login_required
def my_properties(request):
    properties = Property.objects.filter(owner=request.user)
    return render(request, 'propertyapp/my_properties.html', {'properties': properties})

# views.py

@login_required
def edit_property(request, pk):
    property = get_object_or_404(Property, pk=pk, owner=request.user)
    if request.method == 'POST':
        property.title = request.POST['title']
        property.description = request.POST['description']
        property.location = request.POST['location']
        property.price = request.POST['price']
        property.property_type = request.POST['property_type']
        property.save()
        messages.success(request, 'Property updated!')
        return redirect('propertyapp:my_properties')   # <<< fixed
    return render(request, 'propertyapp/edit_property.html', {'property': property})


@login_required
def delete_property(request, pk):
    property = get_object_or_404(Property, pk=pk, owner=request.user)
    property.delete()
    messages.success(request, 'Property deleted!')
    return redirect('propertyapp:my_properties')       # <<< fixed

@login_required
def send_enquiry(request, pk):
    property = get_object_or_404(Property, pk=pk, is_approved=True)
    if request.method == 'POST':
        enquiry = Enquiry.objects.create(
            user=request.user,
            property=property,
            message=request.POST['message']
        )

        # -------- Email to owner --------
        owner_email = property.owner.email
        if owner_email:
            subject = f"New enquiry for your property: {property.title}"
            body = (
                f"Hello {property.owner.username},\n\n"
                f"You have received a new enquiry for your property '{property.title}'.\n\n"
                f"From user: {request.user.username}\n"
                f"Message:\n{enquiry.message}\n\n"
                f"Location: {property.location}\n"
                f"Price: ₹{property.price}\n\n"
                "Please login to Smart Real Estate to respond."
            )
            send_mail(
                subject,
                body,
                settings.DEFAULT_FROM_EMAIL,
                [owner_email],
                fail_silently=True,
            )
        # --------------------------------

        messages.success(request, 'Enquiry sent to owner!')
        return redirect('propertyapp:property_detail', pk=pk)
    return render(request, 'propertyapp/enquiry.html', {'property': property})


def search_properties(request):
    query = request.GET.get('q', '')
    p_type = request.GET.get('type', '')
    max_price = request.GET.get('max_price', '')

    properties = Property.objects.filter(is_approved=True)

    if query:
        properties = properties.filter(
            Q(title__icontains=query) | Q(location__icontains=query)
        )
    if p_type:
        properties = properties.filter(property_type=p_type)
    if max_price:
        properties = properties.filter(price__lte=max_price)

    return render(request, 'propertyapp/search.html', {
        'properties': properties,
        'query': query,
        'type': p_type,
        'max_price': max_price,
    })


def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk, is_approved=True)
    return render(request, 'propertyapp/property_detail.html', {'property': property})



@login_required
def admin_properties(request):
    if not request.user.is_staff:
        return redirect('dashboard')
    properties = Property.objects.all()
    return render(request, 'propertyapp/admin_properties.html', {'properties': properties})


@login_required
def approve_property(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    property = get_object_or_404(Property, pk=pk)
    property.is_approved = True
    property.save()
    messages.success(request, 'Property approved!')
    return redirect('admin_properties')


@login_required
def reject_property(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')
    property = get_object_or_404(Property, pk=pk)
    property.is_approved = False
    property.save()
    messages.success(request, 'Property rejected!')
    return redirect('admin_properties')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('propertyapp:home')
    return render(request, 'propertyapp/login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('propertyapp:home')

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        profile_pic = request.FILES.get("profile_pic")  # optional, if you later add profile model

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect("propertyapp:register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
        )

        # if you want to immediately log them in
        login(request, user)
        messages.success(request, "Account created successfully.")
        return redirect("propertyapp:dashboard")

    return render(request, "propertyapp/register.html")

# views.py

def about(request):
    return render(request, 'propertyapp/about.html')

def property_list(request):
    properties = Property.objects.filter(is_approved=True)
    return render(request, 'propertyapp/property_list.html', {'properties': properties})

def blog_list(request):
    return render(request, 'propertyapp/blog_list.html')

@login_required
def profile(request):
    return render(request, 'propertyapp/profile.html')
