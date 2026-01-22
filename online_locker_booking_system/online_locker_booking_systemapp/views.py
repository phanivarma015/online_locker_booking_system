from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404,reverse
from django.utils import timezone
from .models import *
from .forms import *

# Create your views here.
def home(request):
    return render(request,'home.html',{})

def about(request):
    return render(request,'about.html',{})

def contact(request):
    if request.method == 'POST':
        form = ContactForms(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'contact.html',{"msg":"Contact Posted"})
    return render(request,'contact.html',{})

def customer_register(request):
    if request.method == "POST":
        form = CustomerForms(request.POST,request.FILES)
        email = request.POST["email"]
        if form.is_valid():
            email = form.cleaned_data["email"]
            if Customer.objects.filter(email=email).exists():
                return render(request,"customer_register.html",{"msg":"This Email All Ready Exists"})
            else:
                form.save()
                messages.success(request,"Registered Successfully")
                return redirect("customer_login")
        else:
            return render(request,"customer_login.html",{"msg":"Invalid Data"})
    else:
        return render(request,"customer_register.html",{})

def customer_login(request):
    if request.method == "POST":
        email=request.POST["email"]
        password = request.POST["password"]
        login = Customer.objects.filter(email=email,password=password)
        if login.exists():
            if login[0].status == 'accepted':
                request.session["email"] = email
                return render(request,"customer_home.html",{})
            else:
                return render(request,"customer_login.html",{"msg":"Your Account Is "+login[0].status})
        else:
            return render(request,"customer_login.html",{"msg":"Invalid Credentials"})
    else:
        return render(request,"customer_login.html",{})


def customer_home(request):
    return render(request,'customer_home.html',{})

def admin_login(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        login = Admin.objects.filter(email=email, password=password)
        if login.exists():
            request.session["email"] = email
            return render(request, "admin_home.html", {})
        else:
            return render(request, "admin_login.html", {"msg": "Invalid Credentials"})

    else:
        return render(request, "admin_login.html", {})

def admin_home(request):
    return render(request,"admin_home.html",{})


def admin_logout(request):
    return redirect('/admin_login')

def is_customer(request):
    if request.session.__contains__("email"):
        return True
    else:
        return False

def admin_change_password(request):
        email = request.session["email"]
        if is_customer(request):
            if request.method == "POST":
                password = request.POST["old_password"]
                new_password = request.POST["new_password"]
                if password == new_password:
                    return render(request, "admin_change_password.html",{"msg": "Your Old And New Passwords Are Same", "email": email})
                try:
                    users = Admin.objects.get(email=email, password=password)
                    users.password = new_password
                    users.save()
                    messages.success(request, 'Successfully Updated')
                    return redirect("/admin_login")
                except Exception as e:
                    return render(request, "admin_change_password.html", {"msg": "Invalid Data", "email": email})
            else:
                return render(request, "admin_change_password.html", {"email": email})
        else:
            return redirect("/admin_login")

def contact_details(request):
    a = Contact.objects.all()
    msg = "" if not a else ""
    return render(request, "contact_details.html", {"details": a, "msg": msg})
def customer_details(request):
    a = Customer.objects.all()
    return render(request, "customer_details.html", {"x": a})

def accept_customers(request,id):
    contacts = Customer.objects.get(id=id)
    contacts.status = "accepted"
    contacts.save()
    return redirect("/customer_details")

def reject_customers(request,id):
    contacts = Customer.objects.get(id=id)
    contacts.status = "rejected"
    contacts.save()
    return redirect("/customer_details")


def customer_logout(request):
    return redirect("/customer_login")

def customer_profile(request):
    email = request.session["email"]
    details = Customer.objects.get(email=email)
    return render(request, "customer_profile.html", {"x": details})

def add_notifications(request):
    if request.method == 'POST':
        form = NotificationForms(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'add_notifications.html',{"msg":"Notification Sent"})
    return render(request,'add_notifications.html',{})

def view_notifications(request):
    a = Notifications.objects.all()
    return render(request, "view_notifications.html", {"details": a})



def customer_change_password(request):
    email = request.session["email"]
    if is_customer(request):
        if request.method == "POST":
            password = request.POST["old_password"]
            new_password = request.POST["new_password"]
            if password == new_password:
                return render(request, "customer_change_password.html",
                              {"msg": "Your Old And New Passwords Are Same", "email": email})
            try:
                users = Customer.objects.get(email=email, password=password)
                users.password = new_password
                users.save()
                messages.success(request, 'Successfully Updated')
                return redirect("/customer_login")
            except Exception as e:
                print(e)
                return render(request, "customer_change_password.html", {"msg": "Invalid Data", "email": email})
        else:
            return render(request, "customer_change_password.html", {"email": email})
    else:
        return redirect("/customer_login")

def vendor_change_password(request):
    email = request.session["email"]
    if is_customer(request):
        if request.method == "POST":
            password = request.POST["old_password"]
            new_password = request.POST["new_password"]
            if password == new_password:
                return render(request, "vendor_change_password.html",{"msg": "Your Old And New Passwords Are Same", "email": email})
            try:
                users = Vendor.objects.get(email=email, password=password)
                users.password = new_password
                users.save()
                messages.success(request, 'Successfully Updated')
                return redirect("/vendor_login")
            except Exception as e:
                print(e)
                return render(request, "vendor_change_password.html", {"msg": "Invalid Data", "email": email})
        else:
            return render(request, "vendor_change_password.html", {"email": email})
    else:
        return redirect("/vendor_login")


def customer_view_notifications(request):
    a = Notifications.objects.all()
    return render(request, "customer_view_notifications.html", {"details": a})


def vendor_login(request):
    if request.method == "POST":
        email=request.POST["email"]
        password = request.POST["password"]
        login = Vendor.objects.filter(email=email,password=password)
        if login.exists():
            if login[0].status == 'accepted':
                request.session["email"] = email
                return render(request,"vendor_home.html",{})
            else:
                return render(request,"vendor_login.html",{"msg":"Your Account Is "+login[0].status})
        else:
            return render(request,"vendor_login.html",{"msg":"Invalid Credentials"})
    else:
        return render(request,"vendor_login.html",{})

def vendor_home(request):
    return render(request, 'vendor_home.html', {})

def vendor_register(request):
    if request.method == "POST":
        form = VendorForms(request.POST,request.FILES)
        email = request.POST["email"]
        if form.is_valid():
            email = form.cleaned_data["email"]
            if Vendor.objects.filter(email=email).exists():
                return render(request,"vendor_register.html",{"msg":"This Email Is All Ready Exists"})
            else:
                form.save()
                messages.success(request, "Registered Successfully")
                return redirect("vendor_login")
        else:
            return render(request,"vendor_register.html",{"msg":"Invalid Data"})
    else:
        return render(request,"vendor_register.html",{})

def vendor_details(request):
    a = Vendor.objects.all()
    return render(request, "vendor_details.html", {"x": a})

def accept_vendors(request,id):
    contacts = Vendor.objects.get(id=id)
    contacts.status = "accepted"
    contacts.save()
    return redirect("/vendor_details")

def reject_vendors(request,id):
    contacts = Vendor.objects.get(id=id)
    contacts.status = "rejected"
    contacts.save()
    return redirect("/vendors_details")

def vendor_profile(request):
    email = request.session["email"]
    details = Vendor.objects.get(email=email)
    return render(request, "vendor_profile.html", {"x": details})

def vendor_logout(request):
    return redirect('/vendor_login')

def vendor_blog(request):
    email = request.session["email"]
    if request.method == 'POST':
        form = BlogForms(request.POST,request.FILES)
        print(form.errors)
        if form.is_valid():
            form.save()
            return render(request,'vendor_blog.html',{"msg":"Blog Posted"})
        else:
            return render(request,"vendor_blog.html",{"msg":"Invalid Data"})
    else:
        return render(request,"vendor_blog.html",{"email":email})

def view_blog(request):
    email = request.session['email']
    a = Blog.objects.filter(email=email)
    return render(request, "view_blog.html", {"x": a})

def vendor_blog_details(request):
    a = Blog.objects.all()
    return render(request, "vendor_blog_details.html", {"x": a})

def delete_blog(request,id):
    details = Blog.objects.get(id=id)
    details.delete()
    return redirect("/view_blog")

def add_locker(request):
    email = request.session["email"]
    if request.method == "POST":
        form = LockForms(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return render(request,"add_locker.html",{"msg":"Locker Added Successfully"})
        else:
            return render(request,"add_locker.html",{"msg":"Invalid Data"})
    return render(request,"add_locker.html",{"email":email})
def view_all_lockers(request):
    a = Lock.objects.all()
    return render(request, "view_all_lockers.html", {"x": a})


def book(request, id):
    email = request.session.get('email')
    customer = Customer.objects.filter(email=email).first()
    locker = get_object_or_404(Lock, id=id)

    if request.method == 'POST':
        form = BookLockerForms(request.POST, request.FILES)
        if form.is_valid():
            start_time = form.cleaned_data['start_datetime']
            end_time = form.cleaned_data['expected_datetime']

            # Check for overlapping bookings
            overlapping_bookings = BookLocker.objects.filter(
                locker_id_id=locker.id,  # Use locker_id_id for the foreign key lookup
                start_datetime__lt=end_time,
                expected_datetime__gt=start_time
            )

            if overlapping_bookings.exists():
                return render(request, "book.html", {
                    "error": "This Locker Is Already Booked During The Requested Time.",
                    "locker": locker,
                    "email": email,
                    "form": form,
                })

            # No conflicts, save the booking
            booking = form.save(commit=False)
            booking.locker = locker
            booking.customer = customer  # Assuming BookLocker has a customer field
            booking.save()

            return redirect("/view_customer_lockers")
        else:
            return render(request, "book.html", {
                "error": "Invalid Data Submitted. Please Check The Form And Try Again.",
                "form": form,
                "locker": locker,
                "email": email,
            })

    # GET request
    form = BookLockerForms()
    return render(request, "book.html", {
        "form": form,
        "locker": locker,
        "email": email,
    })


def view_customer_lockers(request):
    email = request.session['email']
    a = BookLocker.objects.filter(email=email)
    return render(request,"view_customer_lockers.html",{"x":a})

def vendor_view_notifications(request):
    a = Notifications.objects.all()
    message = "" if not a.exists() else ""
    return render(request, "vendor_view_notifications.html", {"details": a, "msg": message})


def view_vendor_bookings(request,id):
    x = Lock.objects.get(id=id)
    a = BookLocker.objects.filter(locker_id=x.id)
    return render(request,"view_vendor_bookings.html",{"x":a})

def accept_customer_lockers(request,id):
    x = BookLocker.objects.get(id=id)
    x.status = "accepted"
    x.save()
    return redirect(reverse("view_vendor_bookings", args=[x.locker_id.id]))

def reject_customer_lockers(request,id):
    x = BookLocker.objects.get(id=id)
    x.status = "rejected"
    x.save()
    return redirect(reverse("view_vendor_bookings", args=[x.locker_id.id]))

def return_locker(request, id):
    a = get_object_or_404(BookLocker, id=id)

    if request.method == "POST":
        locker_id = request.POST.get("locker_id")
        checkout_datetime = request.POST.get("checkout_datetime")
        final_amount = request.POST.get("final_amount")

        print(f"Locker ID: {locker_id}, Checkout: {checkout_datetime}, Final Amount: {final_amount}")

        # Get the locker entry from the database
        locker = get_object_or_404(BookLocker, id=locker_id)

        # Update values
        locker.checkout_datetime = checkout_datetime
        locker.final_amount = final_amount
        locker.status = "Returned"
        locker.save()

        print(f"Updated Locker Status: {locker.status}")

        # Fix: Get the ID instead of the object
        lock_id = locker.locker_id.id

        return redirect("view_vendor_bookings", id=lock_id)  # Redirect with correct ID

    return render(request, "return_locker.html", {"x": a})

def view_locker(request):
    email = request.session['email']
    a = Lock.objects.filter(email=email)
    return render(request, "view_locker.html",{"x":a})  # Replace with your template

def edit_customer_profile(request,id):
    details = Customer.objects.get(id=id)
    return render(request,"edit_customer_profile.html",{"x":details})

def update_customer_profile(request):
    if request.method == 'POST':
        id = request.POST['id']
        form = Customer.objects.get(id=id)
        form = CustomerForms(request.POST,request.FILES,instance=form)
        if form.is_valid():
            form.save()
            return redirect('/customer_profile')
    return render(request,"customer_profile.html",{})

def edit_vendor_profile(request,id):
    details = Vendor.objects.get(id=id)
    return render(request,"edit_vendor_profile.html",{"x":details})

def update_vendor_profile(request):
    if request.method == 'POST':
        id = request.POST['id']
        form = Vendor.objects.get(id=id)
        form = VendorForms(request.POST,request.FILES,instance=form)
        if form.is_valid():
            form.save()
            return redirect('/vendor_profile')
    return render(request,"vendor_profile.html",{})