from django.contrib import admin
from django.urls import path

from booking import views

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # =====================================
    # ADMIN
    # =====================================

    path(
        'admin/',
        admin.site.urls
    ),

    # =====================================
    # SPLASH PAGE
    # =====================================

    path(
        '',
        views.splash,
        name='splash'
    ),

    # =====================================
    # HOME PAGE
    # =====================================

    path(
        'home/',
        views.home,
        name='home'
    ),

    # =====================================
    # RESORT DETAIL PAGE
    # =====================================

    path(
        'resort/<int:id>/',
        views.resort_detail,
        name='resort_detail'
    ),

    # =====================================
    # CHECKOUT PAGE
    # =====================================

    path(
        'checkout/<int:resort_id>/',
        views.checkout,
        name='checkout'
    ),

    # =====================================
    # PAYMENT SUCCESS PAGE
    # =====================================
    path(
    'payment/<int:resort_id>/',
    views.payment,
    name='payment'
),
    path(
        'payment-success/',
        views.payment_success,
        name='payment_success'
    ),
    path(
    'remove-favourite/<int:id>/',
    views.remove_favourite,
    name='remove_favourite'
),

    # =====================================
    # ADD REVIEW
    # =====================================

    path(
        'review/<int:id>/',
        views.add_review,
        name='add_review'
    ),

    # =====================================
    # FAVOURITES PAGE
    # =====================================

    path(
        'favourites/',
        views.favourites,
        name='favourites'
    ),

    # =====================================
    # ADD TO FAVOURITES
    # =====================================

    path(
        'favourite/<int:id>/',
        views.add_favourite,
        name='add_favourite'
    ),

    # =====================================
    # PACKAGES PAGE
    # =====================================

    path(
        'packages/',
        views.packages,
        name='packages'
    ),

    # =====================================
    # NOTIFICATIONS PAGE
    # =====================================

    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),

    # =====================================
    # SIGNUP
    # =====================================

    path(
        'signup/',
        views.signup,
        name='signup'
    ),

    # =====================================
    # LOGIN
    # =====================================

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    # =====================================
    # LOGOUT
    # =====================================

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),
    path(
    'remove-favourite/<int:id>/',
    views.remove_favourite,
    name='remove_favourite'
),

path(
    'package-checkout/<int:id>/',
    views.package_checkout,
    name='package_checkout'
),

path(
    'package-success/',
    views.package_success,
    name='package_success'
),

]


# =====================================
# MEDIA FILES
# =====================================

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )