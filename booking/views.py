from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth import login, logout

from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm
)

from django.contrib.auth.decorators import login_required

from django.contrib import messages

from django.db.models import Q, Avg

from datetime import datetime
from .models import Notification

from .models import (
    Resort,
    ResortImage,
    Review,
    Booking,
    Favourite,
    Package,
    Notification
)


# =========================================
# SPLASH PAGE
# =========================================

def splash(request):

    return render(
        request,
        'splash.html'
    )


# =========================================
# HOME PAGE
# =========================================

def home(request):

    query = request.GET.get('q')

    resorts = Resort.objects.all().annotate(
        avg_rating=Avg('reviews__rating')
    )

    if query:

        resorts = resorts.filter(

            Q(name__icontains=query) |

            Q(location__icontains=query)

        )

    reviews = Review.objects.all().order_by('-id')[:6]

    return render(

        request,

        'home.html',

        {
            'resorts': resorts,
            'reviews': reviews,
        }
    )


# =========================================
# RESORT DETAIL PAGE
# =========================================

def resort_detail(request, id):

    resort = get_object_or_404(
        Resort,
        id=id
    )

    reviews = Review.objects.filter(
        resort=resort
    ).order_by('-id')

    images = ResortImage.objects.filter(
        resort=resort
    )

    avg_rating = reviews.aggregate(
        Avg('rating')
    )['rating__avg']

    avg_rating = round(avg_rating, 1) if avg_rating else 0

    total_reviews = reviews.count()

    return render(

        request,

        'resort_detail.html',

        {
            'resort': resort,
            'reviews': reviews,
            'images': images,
            'avg_rating': avg_rating,
            'total_reviews': total_reviews,
        }
    )


# =========================================
# ADD TO FAVOURITES
# =========================================

@login_required
def add_favourite(request, id):

    resort = get_object_or_404(
        Resort,
        id=id
    )

    favourite, created = Favourite.objects.get_or_create(

        user=request.user,

        resort=resort

    )

    if created:

        messages.success(
            request,
            'Added To Favourites ❤️'
        )

    else:

        messages.info(
            request,
            'Already In Favourites'
        )

    return redirect(
        'resort_detail',
        id=id
    )


# =========================================
# FAVOURITES PAGE
# =========================================

@login_required
def favourites(request):

    favs = Favourite.objects.filter(
        user=request.user
    ).select_related('resort')

    return render(

        request,

        'favourites.html',

        {
            'favs': favs
        }
    )


# =========================================
# ADD REVIEW
# =========================================

@login_required
def add_review(request, id):

    resort = get_object_or_404(
        Resort,
        id=id
    )

    if request.method == 'POST':

        rating = request.POST.get('rating')

        comment = request.POST.get('comment')

        if not rating or not comment:

            messages.error(
                request,
                'Please fill all fields'
            )

            return redirect(
                'resort_detail',
                id=id
            )

        Review.objects.create(

            resort=resort,

            user=request.user,

            rating=rating,

            comment=comment

        )

        messages.success(

            request,

            'Review Added Successfully ⭐'

        )

    return redirect(
        'resort_detail',
        id=id
    )


# =========================================
# CHECKOUT PAGE
# =========================================

@login_required
def checkout(request, resort_id):

    resort = get_object_or_404(
        Resort,
        id=resort_id
    )

    # =====================================
    # OPEN CHECKOUT PAGE
    # =====================================

    if request.method == "GET":

        check_in = request.GET.get('check_in')
        check_out = request.GET.get('check_out')
        guests = request.GET.get('guests')

        total_days = 1
        total_price = resort.price

        if check_in and check_out:

            try:

                check_in_date = datetime.strptime(
                    check_in,
                    '%Y-%m-%d'
                )

                check_out_date = datetime.strptime(
                    check_out,
                    '%Y-%m-%d'
                )

                total_days = (
                    check_out_date - check_in_date
                ).days

                if total_days <= 0:

                    messages.error(
                        request,
                        'Check-out must be after check-in'
                    )

                    return redirect(
                        'resort_detail',
                        id=resort.id
                    )

                total_price = total_days * resort.price

            except:

                total_days = 1
                total_price = resort.price

        return render(

            request,

            'checkout.html',

            {
                'resort': resort,
                'check_in': check_in,
                'check_out': check_out,
                'guests': guests,
                'total_days': total_days,
                'total_price': total_price,
            }
        )

    # =====================================
    # CONTINUE TO PAYMENT
    # =====================================

    elif request.method == "POST":

        request.session['booking_data'] = {

            'check_in': request.POST.get('check_in'),

            'check_out': request.POST.get('check_out'),

            'guests': request.POST.get('guests'),

            'full_name': request.POST.get('full_name'),

            'phone': request.POST.get('phone'),

            'email': request.POST.get('email'),

            'address': request.POST.get('address'),

            'special_request': request.POST.get(
                'special_request'
            ),

        }

        return redirect(
            'payment',
            resort_id=resort.id
        )


# =========================================
# PAYMENT PAGE
# =========================================


@login_required
def payment(request, resort_id):

    resort = get_object_or_404(
        Resort,
        id=resort_id
    )

    booking_data = request.session.get(
        'booking_data'
    )

    if not booking_data:
        return redirect('home')

    if request.method == "POST":

        payment_method = request.POST.get(
            'payment_method'
        )

        check_in_date = datetime.strptime(
            booking_data['check_in'],
            '%Y-%m-%d'
        )

        check_out_date = datetime.strptime(
            booking_data['check_out'],
            '%Y-%m-%d'
        )

        total_days = (
            check_out_date - check_in_date
        ).days

        total_price = (
            total_days * resort.price
        )

        booking = Booking.objects.create(

            user=request.user,
            resort=resort,

            check_in=booking_data['check_in'],
            check_out=booking_data['check_out'],
            guests=booking_data['guests'],

            
            total_price=total_price,

            payment_status='Paid',
            payment_method=payment_method
        )

        # CREATE NOTIFICATION

        Notification.objects.create(

            user=request.user,

            message=(
                f"🏨 Resort Booked Successfully\n"
                f"Resort: {resort.name}\n"
                f"📍 Location: {resort.location}\n"
                f"📅 Check In: {booking.check_in}\n"
                f"📅 Check Out: {booking.check_out}\n"
                f"👥 Guests: {booking.guests}\n"
                f"💰 Total Paid: ₹{booking.total_price}"
            )
        )

        # CLEAR SESSION

        if 'booking_data' in request.session:
            del request.session['booking_data']

        return redirect(
            'payment_success'
        )

    check_in_date = datetime.strptime(
        booking_data['check_in'],
        '%Y-%m-%d'
    )

    check_out_date = datetime.strptime(
        booking_data['check_out'],
        '%Y-%m-%d'
    )

    total_days = (
        check_out_date - check_in_date
    ).days

    total_price = (
        total_days * resort.price
    )

    return render(
        request,
        'payment.html',
        {
            'resort': resort,
            'booking_data': booking_data,
            'total_days': total_days,
            'total_price': total_price,
        }
    )


# =========================================
# PAYMENT SUCCESS PAGE
# =========================================

@login_required
def payment_success(request):

    booking = Booking.objects.filter(
        user=request.user
    ).select_related(
        'resort'
    ).order_by(
        '-id'
    ).first()

    return render(
        request,
        'payment_success.html',
        {
            'booking': booking
        }
    )
# =========================================
# REMOVE FAVOURITE
# =========================================

@login_required
def remove_favourite(request, id):

    resort = get_object_or_404(
        Resort,
        id=id
    )

    Favourite.objects.filter(
        user=request.user,
        resort=resort
    ).delete()

    messages.success(
        request,
        'Removed From Favourites'
    )

    return redirect('favourites')

# =========================================
# PACKAGES PAGE
# =========================================

def packages(request):

    packages = Package.objects.all()

    return render(

        request,

        'packages.html',

        {
            'packages': packages
        }
    )


# =========================================
# NOTIFICATIONS PAGE
# =========================================



# =========================================
# SIGNUP
# =========================================

def signup(request):

    if request.method == 'POST':

        form = UserCreationForm(
            request.POST
        )

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            messages.success(
                request,
                'Account Created Successfully 🎉'
            )

            return redirect('home')

        else:

            messages.error(
                request,
                'Please Correct The Errors'
            )

    else:

        form = UserCreationForm()

    return render(

        request,

        'signup.html',

        {
            'form': form
        }
    )


# =========================================
# LOGIN
# =========================================

def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(
                request,
                user
            )

            messages.success(
                request,
                f'Welcome {user.username} 👋'
            )

            return redirect('home')

        else:

            messages.error(
                request,
                'Invalid Username Or Password'
            )

    else:

        form = AuthenticationForm()

    return render(

        request,

        'login.html',

        {
            'form': form
        }
    )


# =========================================
# LOGOUT
# =========================================

def logout_view(request):

    logout(request)

    messages.success(
        request,
        'Logged Out Successfully'
    )

    return redirect('home')


@login_required
def remove_favourite(request, id):

    resort = get_object_or_404(
        Resort,
        id=id
    )

    Favourite.objects.filter(
        user=request.user,
        resort=resort
    ).delete()

    messages.success(
        request,
        'Removed from favourites'
    )

    return redirect('favourites')

@login_required
def notifications(request):

    notes = Notification.objects.filter(
        user=request.user
    ).order_by('-id')

    return render(
        request,
        'notifications.html',
        {
            'notes': notes
        }
    )

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404

from .models import Package, Notification


@login_required
def package_checkout(request, id):

    package = get_object_or_404(
        Package,
        id=id
    )

    if request.method == 'POST':

        print("POST RECEIVED")

        Notification.objects.create(
            user=request.user,
           message=(
        f"🎉 Package Booked Successfully\n"
        f"📦 Package: {package.title}\n"
        f"💰 Amount: ₹{package.price}\n"
        f"📅 Travel Date: {request.POST.get('travel_date')}"
    )
        )

        return render(
            request,
            'payment_success.html',
            {
                'package': package
            }
        )

    return render(
        request,
        'package_checkout.html',
        {
            'package': package
        }
    )

@login_required
def package_success(request):
    return render(
        request,
        'package_success.html'
    )



