from django.urls import path

from .views import (
    register,
    verify_otp,
    CustomTokenObtainPairView,
    CustomTokenRefreshView,
    admin_register,
    UserProfileDetailsView,
    create_or_update_user_additional_info,
    callback_request,
    create_staff_user,
    create_subscription,
    verify_and_subscribe,
    subscription_form,
    get_user_subscription,
    forgot_password,
    reset_password,
    get_all_videos,
    get_all_faqs,
    create_rating,
    CreateRazorpayOrder,
    get_items,
    get_certifications,
    home_data,

)

urlpatterns = [
    path('register/', register, name='register_user'),
    path('verify-otp/', verify_otp, name='verify_otp'),
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', CustomTokenRefreshView.as_view(), name='token_refresh'),
    path('admin/register/', admin_register, name='admin-register'),
    path('profile/details/', UserProfileDetailsView.as_view(), name='profile_details'),
    path('user-profile/<int:user_id>/additional-info/', create_or_update_user_additional_info, name='user-profile-additional-info'),
    path('callback/', callback_request, name='create-callback-request'),
    path("create-staff/", create_staff_user, name="create_staff_user"),
    path('create-subscription/', create_subscription, name='create-subscription'),
    path('verify-subscribe/', verify_and_subscribe, name='verify-subscribe'),
    path("create-subscriptions-manually/", subscription_form, name="subscription_form"),
    path("fetch-subscription/", get_user_subscription, name="get_user_subscription"),
    path("forgot-password/", forgot_password, name="forgot_password"),
    path("reset_password/", reset_password, name="reset_password"),
    path('videoUrl/', get_all_videos, name='get-all-videos'),  # List and Create
    path('faq/', get_all_faqs, name='get-all-faqs'),
    path('ratings/create/', create_rating, name='create_rating'),  # Create rating
    path('create-order/', CreateRazorpayOrder.as_view(), name='create-order'),
    path('ourmission/', get_items, name='items'),
    path('certifications/', get_certifications, name='certifications'),
    path('home/', home_data, name='home-data'),

]
